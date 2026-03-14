# Esercizio 1: Creare uno streaming DataFrame leggendo dati da una cartella in tempo reale
# e applicare un filtro su un campo numerico, stampando i risultati su console.

from pyspark.sql import SparkSession
from pyspark.sql.types import StructType, StructField, IntegerType, StringType
import os
os.environ['PYSPARK_PYTHON'] = r'D:\window\corsoPyData\corsoB\venv\Scripts\python.exe'
os.environ['PYSPARK_DRIVER_PYTHON'] = r'D:\window\corsoPyData\corsoB\venv\Scripts\python.exe'
os.environ["HADOOP_HOME"] = r"D:\window\corsoPyData\hadoop-3.4.2"
os.environ['PATH'] = os.environ['HADOOP_HOME'] + r'\bin;' + os.environ['PATH']


spark = SparkSession.builder \
    .appName("StreamingEsercizio1") \
    .master("local[2]") \
    .getOrCreate()

# Definizione schema
schema = StructType([
    StructField("id", IntegerType(), True),
    StructField("categoria", StringType(), True),
    StructField("valore", IntegerType(), True)
])

# Lettura dati in streaming da cartella 'stream_data'
stream_df = spark.readStream.schema(schema).json("stream_data")

# Filtro campo numerico
filtered_df = stream_df.filter("valore > 50")

# Scrittura su console
query = filtered_df.writeStream.outputMode("append").format("console").start()
query.awaitTermination()


# Crea la cartella stream_data e aggiungi file JSON come:

{"id":1,"categoria":"A","valore":75}
{"id":2,"categoria":"B","valore":30}

# Esercizio 2: Aggregazione su finestre temporali di 30 secondi e conteggio per categoria

from pyspark.sql.functions import window, col
from pyspark.sql.types import TimestampType
import datetime

# Aggiorna schema con timestamp
schema2 = StructType([
    StructField("id", IntegerType(), True),
    StructField("categoria", StringType(), True),
    StructField("valore", IntegerType(), True),
    StructField("ts", TimestampType(), True)
])

stream_df2 = spark.readStream.schema(schema2).json("stream_data")
agg_df = stream_df2.groupBy(
    window(col("ts"), "30 seconds"),
    col("categoria")
).count()

query2 = agg_df.writeStream.outputMode("complete").format("console").start()
query2.awaitTermination()


# I file JSON ora devono avere campo ts:

{"id":1,"categoria":"A","valore":75,"ts":"2025-10-24T10:00:00"}

# Esercizio 3: Simulare join tra stream di vendite e dataset batch di prodotti

# Dataset batch di prodotti
prodotti = [(1,"ProdottoA",100),(2,"ProdottoB",150)]
prodotti_df = spark.createDataFrame(prodotti, ["id_prodotto","nome","prezzo"])

# Stream vendite
schema3 = StructType([
    StructField("id_vendita", IntegerType(), True),
    StructField("id_prodotto", IntegerType(), True),
    StructField("quantita", IntegerType(), True),
    StructField("ts", TimestampType(), True)
])
vendite_stream = spark.readStream.schema(schema3).json("stream_vendite")

# Join stream + batch
joined_df = vendite_stream.join(prodotti_df, vendite_stream.id_prodotto == prodotti_df.id_prodotto)

query3 = joined_df.writeStream.outputMode("append").format("console").start()
query3.awaitTermination()

# Esercizio 4: Testare watermarking con ritardo massimo di 2 minuti

watermark_df = stream_df2 \
    .withWatermark("ts", "2 minutes") \
    .groupBy(
        window(col("ts"), "30 seconds"),
        col("categoria")
    ).count()

query4 = watermark_df.writeStream.outputMode("append").format("console").start()
query4.awaitTermination()