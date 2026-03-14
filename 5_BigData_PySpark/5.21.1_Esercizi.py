# Esercizio 1 — Pipeline ETL batch su dataset simulato
# Creare un dataset simulato CSV con 1 milione di righe e pipeline batch

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, to_date, dayofmonth, month, year
import pandas as pd
import os
import time
import os

os.environ["PYSPARK_PYTHON"] = r"D:\window\corsoPyData\corsoB\venv\Scripts\python.exe"
os.environ["PYSPARK_DRIVER_PYTHON"] = r"D:\window\corsoPyData\corsoB\venv\Scripts\python.exe"
os.environ["HADOOP_HOME"] = r"D:\window\corsoPyData\hadoop-3.4.2"
os.environ['PATH'] = os.environ['HADOOP_HOME'] + r'\bin;' + os.environ['PATH']


spark = SparkSession.builder \
    .appName("ETL_Batch_Simulated") \
    .master("local[*]") \
    .getOrCreate()

# Directory dati
os.makedirs("data/bronze", exist_ok=True)
os.makedirs("data/silver", exist_ok=True)
os.makedirs("data/gold", exist_ok=True)

# Creazione dataset simulato CSV (1 milione di righe)
csv_path = "data/bronze/events.csv"
if not os.path.exists(csv_path):
    df_csv = pd.DataFrame({
        "event_id": range(1, 1000001),
        "event_type": ["click","purchase","view","signup"]*250000,
        "event_ts": pd.date_range("2025-01-01", periods=1000000, freq="T"),
        "value": [i%100 for i in range(1, 1000001)],
        "country": ["US","FR","DE","IT"]*250000
    })
    df_csv.to_csv(csv_path, index=False)

# Lettura batch
start_time = time.time()
df = spark.read.csv(csv_path, header=True, inferSchema=True)

# Trasformazioni: rimuovere null e convertire date
df_clean = df.dropna().withColumn("event_date", to_date(col("event_ts")))

# Salvataggio zona Silver
df_clean.write.mode("overwrite").parquet("data/silver/events_parquet")

# Aggregazione Gold: per giorno e paese
df_gold = df_clean.groupBy("event_date", "country").sum("value").withColumnRenamed("sum(value)", "total_value")
df_gold.write.mode("overwrite").parquet("data/gold/agg_daily_country")

end_time = time.time()
print(f"Tempo batch ETL: {end_time-start_time:.2f} s")

# Esercizio 2 — Streaming e near-real-time
# Simulazione flusso eventi con cartella temporanea

from pyspark.sql.types import StructType, StructField, IntegerType, StringType, TimestampType
from pyspark.sql.functions import col

# Schema eventi
schema = StructType([
    StructField("event_id", IntegerType(), True),
    StructField("event_type", StringType(), True),
    StructField("event_ts", TimestampType(), True),
    StructField("value", IntegerType(), True),
    StructField("country", StringType(), True)
])

# Lettura streaming da cartella "data/stream_input"
os.makedirs("data/stream_input", exist_ok=True)

stream_df = spark.readStream.schema(schema).csv("data/stream_input")

# Trasformazioni base
stream_transformed = stream_df.dropna().withColumn("event_date", to_date(col("event_ts")))

# Scrittura su Delta Lake (simulata con parquet locale)
checkpoint_path = "data/stream_checkpoint"
os.makedirs("data/delta_output", exist_ok=True)

query = stream_transformed.writeStream \
    .format("parquet") \
    .option("path", "data/delta_output") \
    .option("checkpointLocation", checkpoint_path) \
    .outputMode("append") \
    .start()

# Nota: per testare interruzioni, aggiungi nuovi CSV nella cartella 'stream_input'
# e riavvia lo stream per vedere che i dati vengono recuperati dal checkpoint
# query.awaitTermination(timeout=30) # usa timeout breve per test locale
query.stop()

# Esercizio 3 — Ottimizzazione e monitoraggio
# Applicare caching, broadcast join e Z-Ordering (simulata con partizionamento)

from pyspark.sql.functions import broadcast

# Lettura dati Silver
df_silver = spark.read.parquet("data/silver/events_parquet")

# Cache dataset intermedi
df_silver.cache()

# Creazione dataset fittizio per join
df_country_info = spark.createDataFrame([
    ("US", "North America"), ("FR", "Europe"), ("DE", "Europe"), ("IT", "Europe")
], ["country", "region"])

# Join broadcast per ottimizzazione
df_joined = df_silver.join(broadcast(df_country_info), on="country", how="left")

# Partizionamento (Z-Ordering simulato) per event_date
df_joined.write.mode("overwrite").partitionBy("event_date").parquet("data/optimized/events_partitioned")

# Monitoraggio tramite Spark UI: apri http://localhost:4040 per vedere DAG, shuffle, tasks
# Analizza tempi di esecuzione e shuffle
# Conclusione: caching riduce tempi, broadcast evita shuffle costoso, partizionamento migliora query downstream

spark.stop()