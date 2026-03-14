# Esercizio 1
# Creare un DataFrame Spark a partire da un file CSV
# e calcolare il numero medio di vendite per regione.

import pandas as pd
from pyspark.sql import SparkSession
from pyspark.sql.functions import avg
import numpy as np

# Creiamo il CSV di esempio
csv_file = "vendite_regioni.csv"
df_pd = pd.DataFrame({
    "regione": ["Nord", "Sud", "Est", "Ovest"] * 250_000,
    "vendite": np.random.randint(1, 100, 1_000_000)
})
df_pd.to_csv(csv_file, index=False)

# Avvio SparkSession
spark = SparkSession.builder \
    .appName("Esercizio1") \
    .master("local[*]") \
    .getOrCreate()

# Lettura CSV con Spark
df_spark = spark.read.csv(csv_file, header=True, inferSchema=True)

# Calcolo vendite medie per regione
df_media = df_spark.groupBy("regione").agg(avg("vendite").alias("media_vendite"))
df_media.show()

# Esercizio 2
# Confrontare i tempi di esecuzione della stessa aggregazione
# tra Pandas e Spark su un file di grandi dimensioni.

import time

# Pandas
start = time.time()
media_pandas = df_pd.groupby("regione")["vendite"].mean()
end = time.time()
print("Pandas:\n", media_pandas)
print(f"Tempo Pandas: {end - start:.3f} s\n")

# Spark
start = time.time()
media_spark = df_spark.groupBy("regione").agg(avg("vendite").alias("media_vendite")).collect()
end = time.time()
print("Spark:\n", media_spark)
print(f"Tempo Spark: {end - start:.3f} s\n")

# Esercizio 3
# Convertire un DataFrame Pandas in Spark, applicare una trasformazione
# e riconvertirlo, verificando che i risultati coincidano.

# Conversione Pandas -> Spark
df_spark2 = spark.createDataFrame(df_pd)

# Trasformazione: aggiungere colonna 'vendite_raddoppiate'
df_spark2 = df_spark2.withColumn("vendite_raddoppiate", df_spark2["vendite"] * 2)

# Riconversione Spark -> Pandas
df_pd2 = df_spark2.toPandas()

# Verifica risultati
assert all(df_pd2["vendite_raddoppiate"] == df_pd2["vendite"] * 2)
print("Trasformazione verificata: tutti i valori raddoppiati corretti.")

# Stop SparkSession
spark.stop()