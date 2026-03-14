import os
import pandas as pd
import dask.dataframe as dd
from pyspark.sql import SparkSession
from delta import configure_spark_with_delta_pip

# CONFIGURAZIONE
BASE_DIR = "./data_local"
PARQUET_DIR = os.path.join(BASE_DIR, "parquet")
JSON_DIR = os.path.join(BASE_DIR, "json")
N_RECORDS = 500_000   # Modificabile
BATCH_SIZE = 100_000
RANDOM_SEED = 42

builder = SparkSession.builder \
    .appName("BigData").getOrCreate() \
    .config("spark.sql.extensions", "io.delta.sql.DeltaSparkSessionExtension") \
    .config("spark.sql.catalog.spark_catalog", "org.apache.spark.sql.delta.catalog.DeltaCatalog")

spark = configure_spark_with_delta_pip(builder).getOrCreate()

# Esempio 1 - lettura db molto grande applicando trasformazioni

pdf = pd.read_csv("big_sales.csv",  usecols=["date", "store", "sales"], dtype={"store": "category"})

ddf = dd.from_pandas(pdf, npartitions=10)

sales_per_store = ddf.groupBy("store")["sales"].sum().compute()

print(sales_per_store)

# Esempio 2 - DeltaLake

from pyspark.sql.functions import col, to_date, sum, count

df_raw = spark.read.format("delta").load("./data/bronze/events")

df_clean = df_raw.filter(col("sales").isNotNull()).withColumn("sales_date", to_date(col("date")))

agg = df_clean.groupBy("sales_date", "store").agg(sum("sales").alias("total_sales"), count("*").alias("num_sales"))

agg.write.format("delta").mode("overwrite").partitionBy("sales_date").save("./data/gold/events")

# Esempio 3 - pipeline distributia con MLlib e MLflow

from pyspark.ml.feature import VectorAssembler, StringIndexer
from pyspark.ml.regression import LinearRegression
import mlflow
import mlflow.spark

mlflow.set_experiment("sales_forecast")

indexer = StringIndexer(inputCol="store", outputCol="store_index")
agg_indexed = indexer.fit(agg).transform(agg)

with mlflow.start_run():
    assembler = VectorAssembler(inputCols=["num_sales", "store_index"], outputCol="feature")
    df_features = assembler.transform(agg_indexed).select("feature", "total_sales")

    lr = LinearRegression(featuresCol="feature", labelCol="total_sales")
    model = lr.fit(df_features)

    mlflow.spark.log_model(model, "linear_sales_model")

# Esempio 4 - query distribuita e caching

agg_indexed.createOrReplaceGlobalTempView("sales_table")

spark.catalog.cacheTable("sales_table")

result = spark.sql("""
    SELECT store, AVG(total_sales) as avg_sales 
    FROM sales_table 
    GROUP BY store
    ORDER BY avg_sales DESC
""")

result.show()