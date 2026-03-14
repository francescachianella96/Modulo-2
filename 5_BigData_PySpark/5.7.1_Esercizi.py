# Esercizio 1
# creare una mini-pipeline ETL con Spark che legga dati da CSV, li pulisca e li salvi in parquet

from pyspark.sql import SparkSession
from pyspark.sql.functions import col

# avvio Spark
spark = SparkSession.builder \
    .appName("ETL Pipeline") \
    .getOrCreate()

# EXTRACT
df = spark.read.csv("vendite.csv", header=True, inferSchema=True)

# TRANSFORM (pulizia dati)
df_clean = df.dropna() \
             .filter(col("importo") > 0)

# LOAD
df_clean.write.mode("overwrite").parquet("vendite_parquet")

print("Pipeline ETL completata")

# Esercizio 2
# Configura un DAG Airflow che auotmatizzi le tre fasi di un processo ETL

from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

default_args = {
    "owner": "airflow",
    "start_date": datetime(2024, 1, 1)
}

dag = DAG(
    "etl_pipeline",
    default_args=default_args,
    schedule_interval="@daily"
)

extract = BashOperator(
    task_id="extract",
    bash_command="python extract.py",
    dag=dag
)

transform = BashOperator(
    task_id="transform",
    bash_command="python transform.py",
    dag=dag
)

load = BashOperator(
    task_id="load",
    bash_command="python load.py",
    dag=dag
)

extract >> transform >> load

# Esercizio 3
# Simulare un flusso streaming con Kafka con Spark Structured Streaming e visualizzare i dati in console in tempo reale

from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("KafkaStreaming") \
    .getOrCreate()

df = spark.readStream \
    .format("kafka") \
    .option("kafka.bootstrap.servers", "localhost:9092") \
    .option("subscribe", "vendite") \
    .load()

from pyspark.sql.functions import col

df_value = df.selectExpr("CAST(value AS STRING)")

query = df_value.writeStream \
    .outputMode("append") \
    .format("console") \
    .start()

query.awaitTermination()