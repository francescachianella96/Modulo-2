# esempio 1 - operazioni base con spark dataframe

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, avg
import os

os.environ["PYSPARK_PYTHON"] = r"C:/Users/chian/AppData/Local/Python/pythoncore-3.14-64/python.exe"
os.environ["PYSPARK_DRIVER_FUNCTION"] = r"C:/Users/chian/AppData/Local/Python/pythoncore-3.14-64/python.exe"


spark = SparkSession.builder.appName("Spark_vs_Pandas").getOrCreate()

# Creazione di un DataFrame Spark
data = [("Anna", 28, "Roma"), ("Luca", 35, "Milano"), ("Sara", 42, "Torino"), ("Marco", 29, "Roma")]
columns = ["Nome", "Età", "Città"]
df = spark.createDataFrame(data, columns)

# operazioni di trasformazione su df
roma_df = df.filter(col("Città") == "Roma")
# con alias rinominiamo la colonna risultante
media_eta = df.groupBy("Città").agg(avg("Età").alias("Età_media"))

roma_df.show()
media_eta.show()

# esempio 2 - confronto tra spark e pandas

import pandas as pd

spark = SparkSession.builder.appName("Spark_vs_Pandas_IO").getOrCreate()

# Lettura di un grande file CSV con Spark
df_spark = spark.read.csv("dati/vendite.csv", header=True, inferSchema=True)
df_spark.groupBy("Regione").sum("Vendite").show(5)

# Confronto: stessa operazione in Pandas
df_pandas = pd.read_csv("dati/vendite.csv")
print(df_pandas.groupby("Regione")["Vendite"].sum().head())

# esempio 3 - conversione tra pandas e spark

spark = SparkSession.builder.appName("Conversione_Pandas_Spark").getOrCreate()

# Creazione DataFrame Pandas
pdf = pd.DataFrame({
    "Prodotto": ["Pizza", "Pasta", "Gelato", "Pizza", "Pasta"],
    "Quantità": [100, 150, 80, 120, 200]
})

# Conversione in Spark DataFrame
sdf = spark.createDataFrame(pdf)
sdf.groupBy("Prodotto").sum("Quantità").show()

# Conversione inversa (Spark → Pandas)
pdf_back = sdf.toPandas()
print(pdf_back.head())


