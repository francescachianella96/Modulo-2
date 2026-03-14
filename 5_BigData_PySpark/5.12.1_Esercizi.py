# -*- coding: utf-8 -*-
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, lit
import time
import os
os.environ["PYSPARK_PYTHON"] = r"D:\window\corsoPyData\corsoB\venv\Scripts\python.exe"
os.environ["PYSPARK_DRIVER_PYTHON"] = r"D:\window\corsoPyData\corsoB\venv\Scripts\python.exe"
os.environ["HADOOP_HOME"] = r"D:\window\corsoPyData\hadoop-3.4.2"
os.environ['PATH'] = os.environ['HADOOP_HOME'] + r'\bin;' + os.environ['PATH']

# Setup Spark
spark = SparkSession.builder \
    .appName("Esercizi Spark Local") \
    .master("local[*]") \
    .getOrCreate()

# Esercizio 1
# Consegna: Creare un DataFrame di grandi dimensioni e testare repartition() e coalesce(), osservando tempi e numero di partizioni.

# Creazione DataFrame grande (1 milione di righe)
df_large = spark.range(0, 1_000_000).withColumn("valore", col("id")*2)

print("Numero partizioni iniziali:", df_large.rdd.getNumPartitions())

# Misuriamo il tempo con repartition (aumenta partizioni)
start = time.time()
df_repart = df_large.repartition(8)
df_repart.count()
print("Tempo repartition 8 partizioni:", time.time() - start)
print("Numero partizioni dopo repartition:", df_repart.rdd.getNumPartitions())

# Misuriamo il tempo con coalesce (riduce partizioni)
start = time.time()
df_coal = df_repart.coalesce(2)
df_coal.count()
print("Tempo coalesce 2 partizioni:", time.time() - start)
print("Numero partizioni dopo coalesce:", df_coal.rdd.getNumPartitions())

# Esercizio 2
# Consegna: Applicare caching su un DataFrame usato in più aggregazioni e confrontare i tempi di esecuzione con e senza cache.

# DataFrame per aggregazioni
df_cache = df_large.withColumn("group", col("id") % 10)

# Senza cache
start = time.time()
df_cache.groupBy("group").sum("valore").collect()
df_cache.groupBy("group").avg("valore").collect()
print("Tempo senza cache:", time.time() - start)

# Con cache
df_cache.cache()
start = time.time()
df_cache.groupBy("group").sum("valore").collect()
df_cache.groupBy("group").avg("valore").collect()
print("Tempo con cache:", time.time() - start)

# Esercizio 3
# Provare a fare join tra DataFrame grandi e piccoli usando broadcast, misurando la differenza di performance rispetto a un join standard.

from pyspark.sql.functions import broadcast

# DataFrame piccolo
df_small = spark.createDataFrame([(i, f"categoria_{i}") for i in range(10)], ["group", "categoria"])

# Join standard
start = time.time()
df_join_std = df_cache.join(df_small, on="group")
df_join_std.count()
print("Tempo join standard:", time.time() - start)

# Join con broadcast
start = time.time()
df_join_broadcast = df_cache.join(broadcast(df_small), on="group")
df_join_broadcast.count()
print("Tempo join con broadcast:", time.time() - start)

# Esercizio 4
#Analizzare lo skew dei dati su chiavi specifiche e sperimentare il salting per bilanciare le partizioni.

# Creiamo skew artificiale: gruppo 0 molto più grande
df_skew = df_large.withColumn("skew_key", (col("id") % 10).cast("string"))
df_skew = df_skew.union(df_large.filter(col("id") < 500_000).withColumn("skew_key", lit("0")))

print("Numero partizioni prima aggregazione:", df_skew.rdd.getNumPartitions())

# Aggregazione senza salting (mostra skew)
start = time.time()
df_skew.groupBy("skew_key").count().collect()
print("Tempo aggregazione senza salting:", time.time() - start)

# Salting: aggiungiamo un numero casuale per distribuire le chiavi skew
from pyspark.sql.functions import concat, rand, floor
df_salted = df_skew.withColumn("salted_key", concat(col("skew_key"), floor(rand()*5).cast("int")))

start = time.time()
df_salted.groupBy("salted_key").count().collect()
print("Tempo aggregazione con salting:", time.time() - start)

spark.stop()