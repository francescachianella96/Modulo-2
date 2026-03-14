# Esercizio 1 
# Creare un DataFrame PySpark a partire da una lista di tuple e applicare filtri e ordinamenti su una colonna numerica

from pyspark.sql import SparkSession
from pyspark.sql.functions import col
import os

os.environ["PYSPARK_PYTHON"] = r"D:\window\corsoPyData\corsoB\venv\Scripts\python.exe"
os.environ["PYSPARK_DRIVER_PYTHON"] = r"D:\window\corsoPyData\corsoB\venv\Scripts\python.exe"
os.environ['HADOOP_HOME'] = r'D:\window\corsoPyData\hadoop-3.4.2'
os.environ['PATH'] = os.environ['HADOOP_HOME'] + r'\bin;' + os.environ['PATH']


# Avvio Spark
spark = SparkSession.builder.master("local[*]").appName("Esercizio1").getOrCreate()

# Lista di tuple
dati = [
    ("Alice", 34),
    ("Bob", 23),
    ("Charlie", 45),
    ("Diana", 29),
    ("Eve", 34)
]

# Creazione DataFrame
df1 = spark.createDataFrame(dati, ["nome", "eta"])

print("\n=== DataFrame originale ===")
df1.show()

# Filtraggio: persone con età > 30
df_filtrato = df1.filter(col("eta") > 30)

# Ordinamento per età decrescente
df_ordinato = df_filtrato.orderBy(col("eta").desc())

print("\n=== Persone con età > 30 ordinate per età decrescente ===")
df_ordinato.show()

# Esercizio 2 
# Leggere un file CSV con PySpark e calcolare il totale delle vendite per categoria, confrontando i tempi con Pandas.

import pandas as pd
import numpy as np
import time

# Creo file CSV di esempio
N = 1_000_000
csv_file = "vendite.csv"
np.random.seed(42)
df_csv = pd.DataFrame({
    "categoria": np.random.choice(["Elettronica", "Cibo", "Abbigliamento", "Giochi"], N),
    "prezzo": np.random.rand(N) * 100
})
df_csv.to_csv(csv_file, index=False)

# PySpark
start = time.perf_counter()
df_spark = spark.read.option("header", True).csv(csv_file, inferSchema=True)
totale_spark = df_spark.groupBy("categoria").sum("prezzo")
totale_spark.show()
tempo_spark = time.perf_counter() - start
print(f"Tempo esecuzione PySpark: {tempo_spark:.3f}s")

# Pandas
start = time.perf_counter()
df_pd = pd.read_csv(csv_file)
totale_pd = df_pd.groupby("categoria")["prezzo"].sum()
print("\nTotale per categoria con Pandas:")
print(totale_pd)
tempo_pd = time.perf_counter() - start
print(f"Tempo esecuzione Pandas: {tempo_pd:.3f}s")

# Esercizio 3 
# Visualizzare il DAG generato da un’operazione PySpark e descrivere come viene suddiviso in job, stages e tasks.

# Operazione complessa: aggiungo una colonna e faccio aggregazione
df3 = df_spark.withColumn("prezzo_scontato", col("prezzo") * 0.9)
df_agg = df3.groupBy("categoria").avg("prezzo_scontato")

# Visualizzazione del DAG (metodo explain con modalità "extended")
print("\n=== DAG spiegato ===")
df_agg.explain(extended=True)

# Nota:
# - Job = ogni azione (es. show(), collect(), write) innesca un job.
# - Stage = parti del job che possono essere eseguite in parallelo (map, shuffle).
# - Task = singole unità di lavoro che processano partizioni dei dati.
#   PySpark divide automaticamente il DAG in stages e tasks per parallelizzare.

# Stop Spark
spark.stop()