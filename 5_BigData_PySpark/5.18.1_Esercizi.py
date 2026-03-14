# Esercizio 1: Creare un DataFrame Delta Lake e sommare per categoria
# Consegna: Creare un DataFrame Delta Lake con dati di vendita e calcolare la somma per categoria.

from pyspark.sql import SparkSession
from delta import *
import os
os.environ['PYSPARK_PYTHON'] = r'D:\window\corsoPyData\corsoB\venv\Scripts\python.exe'
os.environ['PYSPARK_DRIVER_PYTHON'] = r'D:\window\corsoPyData\corsoB\venv\Scripts\python.exe'
os.environ["HADOOP_HOME"] = r"D:\window\corsoPyData\hadoop-3.4.2"
os.environ['PATH'] = os.environ['HADOOP_HOME'] + r'\bin;' + os.environ['PATH']


spark = SparkSession.builder \
    .appName("DeltaLakeEsercizi") \
    .master("local[*]") \
    .config("spark.jars.packages", "io.delta:delta-core_2.12:2.5.0") \
    .config("spark.sql.extensions", "io.delta.sql.DeltaSparkSessionExtension") \
    .config("spark.sql.catalog.spark_catalog", "org.apache.spark.sql.delta.catalog.DeltaCatalog") \
    .getOrCreate()

# Dati di vendita
data = [
    ("A", 100),
    ("B", 200),
    ("A", 150),
    ("C", 50),
    ("B", 100)
]

columns = ["categoria", "importo"]

df = spark.createDataFrame(data, columns)

# Salvataggio in Delta Lake
df.write.format("delta").mode("overwrite").save("delta/sales")

# Lettura Delta Lake
delta_df = spark.read.format("delta").load("delta/sales")

# Somma per categoria
delta_df.groupBy("categoria").sum("importo").show()

# Esercizio 2: Modificare alcuni record e leggere lo stato storico
# Consegna: Modificare alcuni record e leggere lo stato storico dei dati usando Time Travel.

from delta.tables import DeltaTable

delta_table = DeltaTable.forPath(spark, "delta/sales")

# Aggiornare importo della categoria B
delta_table.update(
    condition="categoria = 'B'",
    set={"importo": "importo + 50"}
)

# Aggiungere un nuovo record
new_data = [("C", 75)]
spark.createDataFrame(new_data, ["categoria", "importo"]) \
    .write.format("delta").mode("append").save("delta/sales")

# Visualizzare lo stato corrente
print("Stato corrente:")
delta_table.toDF().show()

# Time Travel: leggere lo stato precedente (versione 0)
print("Stato storico (versione 0):")
historic_df = spark.read.format("delta").option("versionAsOf", 0).load("delta/sales")
historic_df.show()

# Esercizio 3: Streaming pipeline in Delta Lake
# Consegna: Implementare una pipeline streaming che aggiunge nuovi ordini e verifica consistenza con scritture concorrenti.

from pyspark.sql.types import StructType, StructField, StringType, IntegerType

schema = StructType([
    StructField("categoria", StringType(), True),
    StructField("importo", IntegerType(), True)
])

# Creare uno streaming DataFrame da una cartella locale
stream_df = spark.readStream.schema(schema).json("stream_orders")  # cartella dove metti i JSON nuovi ordini

# Scrittura in Delta Lake
query = stream_df.writeStream \
    .format("delta") \
    .outputMode("append") \
    .option("checkpointLocation", "delta/checkpoints") \
    .start("delta/sales")

# Attendere 30 secondi per simulare streaming
query.awaitTermination(30)

# Leggere lo stato aggiornato
print("Stato finale Delta Lake dopo streaming:")
spark.read.format("delta").load("delta/sales").show()

# Fermare query streaming
query.stop()