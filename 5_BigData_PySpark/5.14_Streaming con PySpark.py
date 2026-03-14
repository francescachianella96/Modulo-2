from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder.appName("StreamingExample") \
    .getOrCreate()

# --- Lettura in streaming da cartella CSV ---
stream_df = spark.readStream.format("csv") \
    .option("header", "true") \
    .schema("ts TIMESTAMP, valore DOUBLE, categoria STRING, id INT") \
    .load(r"D:\window\corsoPyData\corsoB\vendite")

# --- Filtraggio e selezione colonne ---
filtered_df = stream_df.filter(col("valore") > 350)

# --- Output su console ---
query = filtered_df.writeStream.outputMode("append") \
    .format("console") \
    .option("truncate", False) \
    .start()

query.awaitTermination()




from pyspark.sql.functions import window, avg, max, min

# Aggregazioni su finestre di 1 minuto
windowed_agg = filtered_df.groupBy(
    window("ts", "1 minute"), "categoria"
).agg(
    avg("valore").alias("media_valore"),
    max("valore").alias("max_valore"),
    min("valore").alias("min_valore"),
)

# Output aggiornato su console
query = windowed_agg.writeStream.outputMode("update") \
    .format("console") \
    .option("truncate", False) \
    .start()

query.awaitTermination()




# Lettura dataset batch di prodotti
batch_df = spark.read.format("csv").option("header","true") \
    .schema("id INT, nome STRING, prezzo DOUBLE") \
    .load("prodotti.csv")

# Join in tempo reale tra stream e batch per arricchire lo stream
enriched_stream = filtered_df.join(batch_df, filtered_df.id == batch_df.id, "left") \
    .select(filtered_df.id, "categoria", "valore", "ts", "nome", "prezzo") \
    .withColumnRenamed("valore", "quantita")

# Output su console
query = enriched_stream.writeStream.outputMode("append") \
    .format("console") \
    .option("truncate", False) \
    .start()

query.awaitTermination()
