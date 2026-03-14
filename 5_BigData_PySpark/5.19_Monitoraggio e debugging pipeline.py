import os
import time


os.environ["PYSPARK_PYTHON"] = r"D:\window\corsoPyData\corsoB\venv\Scripts\python.exe"
os.environ["PYSPARK_DRIVER_PYTHON"] = r"D:\window\corsoPyData\corsoB\venv\Scripts\python.exe"
os.environ["HADOOP_HOME"] = r"D:\window\corsoPyData\hadoop-3.4.2"
os.environ['PATH'] = os.environ['HADOOP_HOME'] + r'\bin;' + os.environ['PATH']

from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("MonitoraggioDemo").getOrCreate()

# Esempio 1

# Lettura di un dataset grande
df = spark.read.csv("dataset.csv", header=True, inferSchema=True)

# Trasformazione con filtri e aggregazioni
df_filtered = df.filter(df["valore"] > 15).groupBy("categoria").count()

# Azione finale per triggerare l'esecuzione
df_filtered.show()


# Esempio 2

import logging
logging.basicConfig(level=logging.INFO)

try:
    df_filtered = df.withColumn("valore_raddoppiato", df["valore"] * 2)
    df_filtered.show()
except Exception as e:
    logging.error("Errore nell’esecuzione della pipeline PySpark: %s", e)

# Esempio 3

try:
    metrics_java = spark._jsc.sc().getExecutorMemoryStatus()
    metrics_map = spark._jvm.scala.collection.JavaConversions.mapAsJavaMap(metrics_java)
    for executor, mem in metrics_map.items():
        print(f"{executor} -> Memoria totale: {mem._1()} bytes, Memoria libera: {mem._2()} bytes")
except Exception as e:
    print("⚠️ Nessun executor attivo (esecuzione in locale).")

# Profiling di un'operazione complessa
start_time = time.time()
df.groupBy("categoria").agg({"valore": "avg"}).collect()
end_time = time.time()
print(f"Tempo totale di esecuzione: {end_time - start_time:.2f} secondi")