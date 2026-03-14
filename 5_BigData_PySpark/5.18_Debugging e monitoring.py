
from pyspark.sql import SparkSession
from pyspark.sql.functions import col
from delta import configure_spark_with_delta_pip
import pandas as pd

builder = SparkSession.builder.appName("EsempioDelta") \
    .config("spark.sql.extensions", "io.delta.sql.DeltaSparkSessionExtension") \
    .config("spark.sql.catalog.spark_catalog", "org.apache.spark.sql.delta.catalog.DeltaCatalog")

spark = configure_spark_with_delta_pip(builder).getOrCreate()

# Esercizio 1

# Creazione DataFrame Pandas
pdf = pd.DataFrame({
    "id": range(1, 6),
    "categoria": ["A", "B", "A", "C", "B"],
    "quantita": [10, 20, 15, 5, 25]
})

# Conversione in DataFrame Spark
df = spark.createDataFrame(pdf)

# Scrittura in Delta Lake
df.write.format("delta").mode("overwrite").save("dati/delta/prodotti")

# Esercizio 2


# Lettura dati
df_delta = spark.read.format("delta").load("dati/delta/prodotti")

# Query sui dati attuali
df_delta.groupBy("categoria").sum("quantita").show()

# Scrittura di un aggiornamento
df_delta.filter(col("id") == 3).withColumn("quantita", col("quantita") + 5) \
        .write.format("delta").mode("overwrite").option("overwriteSchema", "true") \
        .save("dati/delta/prodotti")

# Lettura dati storici
df_old = spark.read.format("delta").option("versionAsOf", 0).load("dati/delta/prodotti")
df_old.show()

# Esercizio 3
from pyspark.sql.types import StructType, StructField, IntegerType, StringType

schema = StructType([
    StructField("id", IntegerType(), True),
    StructField("categoria", StringType(), True),
    StructField("quantita", IntegerType(), True)
])

# Lettura streaming dati CSV
df_stream = spark.readStream.schema(schema).csv("dati/stream_input")

# Scrittura unificata in Delta Lake
query = df_stream.writeStream.format("delta").outputMode("append") \
        .option("checkpointLocation", "dati/delta/checkpoints") \
        .start("dati/delta/prodotti_stream")
query.awaitTermination(10)
