# Esercizio 1: S3 CSV
# Consegna: Configurare un bucket S3 e caricare un dataset CSV, 
# quindi leggere i dati con PySpark e calcolare la somma per categoria.

from pyspark.sql import SparkSession
from pyspark.sql.functions import sum as _sum
import os
os.environ['PYSPARK_PYTHON'] = r'D:\window\corsoPyData\corsoB\venv\Scripts\python.exe'
os.environ['PYSPARK_DRIVER_PYTHON'] = r'D:\window\corsoPyData\corsoB\venv\Scripts\python.exe'
os.environ["HADOOP_HOME"] = r"D:\window\corsoPyData\hadoop-3.4.2"
os.environ['PATH'] = os.environ['HADOOP_HOME'] + r'\bin;' + os.environ['PATH']


spark = SparkSession.builder \
    .appName("CloudDatasets") \
    .master("local[*]") \
    .getOrCreate()

# Simuliamo S3 con una cartella locale "s3_bucket"
csv_path = "s3_bucket/dati.csv"

# Creiamo un CSV di esempio (solo locale)
import pandas as pd
df_csv = pd.DataFrame({
    "categoria": ["A", "B", "A", "C", "B"],
    "valore": [10, 20, 30, 40, 50]
})
df_csv.to_csv(csv_path, index=False)

# Lettura con PySpark
df_s3 = spark.read.option("header", True).csv(csv_path)
df_s3 = df_s3.withColumn("valore", df_s3["valore"].cast("integer"))

# Aggregazione per categoria
agg_s3 = df_s3.groupBy("categoria").agg(_sum("valore").alias("somma_valori"))
agg_s3.show()


# Esercizio 2: GCS JSON
# Consegna: Caricare un dataset JSON su GCS, filtrare e aggregare i dati 
# usando PySpark DataFrame API, e scrivere i risultati in Parquet.

# Simuliamo GCS con cartella locale "gcs_bucket"
json_path = "gcs_bucket/dati.json"
parquet_output = "gcs_bucket/output.parquet"

# JSON di esempio
import json, os
os.makedirs("gcs_bucket", exist_ok=True)
data_json = [
    {"categoria": "X", "quantita": 5},
    {"categoria": "Y", "quantita": 10},
    {"categoria": "X", "quantita": 15},
    {"categoria": "Z", "quantita": 20}
]
with open(json_path, "w") as f:
    for row in data_json:
        f.write(json.dumps(row) + "\n")

# Lettura JSON
df_gcs = spark.read.json(json_path)

# Filtraggio e aggregazione
df_gcs_filtered = df_gcs.filter(df_gcs["quantita"] > 5)
df_gcs_agg = df_gcs_filtered.groupBy("categoria").agg(_sum("quantita").alias("totale"))
df_gcs_agg.show()

# Scrittura in Parquet
df_gcs_agg.write.mode("overwrite").parquet(parquet_output)


# Esercizio 3: Azure Blob
# Consegna: Creare una pipeline che legge dati da Azure Blob, applica una trasformazione 
# e scrive i risultati in un nuovo container, rispettando lo schema originale.

# Simuliamo Azure Blob con cartella locale "azure_blob/input" e "azure_blob/output"
os.makedirs("azure_blob/input", exist_ok=True)
os.makedirs("azure_blob/output", exist_ok=True)
csv_azure_path = "azure_blob/input/dati.csv"
csv_azure_output = "azure_blob/output/dati_output.csv"

# CSV di esempio
df_azure = pd.DataFrame({
    "nome": ["Alice", "Bob", "Charlie"],
    "punti": [10, 20, 30]
})
df_azure.to_csv(csv_azure_path, index=False)

# Lettura con PySpark
df_azure_spark = spark.read.option("header", True).csv(csv_azure_path)
df_azure_spark = df_azure_spark.withColumn("punti", df_azure_spark["punti"].cast("integer"))

# Trasformazione: aggiungiamo 5 punti a tutti
from pyspark.sql.functions import col
df_transformed = df_azure_spark.withColumn("punti", col("punti") + 5)

# Scrittura nel nuovo "container"
df_transformed.write.option("header", True).mode("overwrite").csv(csv_azure_output)

# Verifica schema originale
df_verifica = spark.read.option("header", True).csv(csv_azure_output)
df_verifica.printSchema()
df_verifica.show()