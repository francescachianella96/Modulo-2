# Esercizio 1
# Creare una pipeline PySpark di lettura, trasformazione e aggregazione
# di un dataset grande e monitorarne l’esecuzione tramite Spark UI.

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, sum as sum_, avg
import time
import logging
import os

os.environ["PYSPARK_PYTHON"] = r"D:\window\corsoPyData\corsoB\venv\Scripts\python.exe"
os.environ["PYSPARK_DRIVER_PYTHON"] = r"D:\window\corsoPyData\corsoB\venv\Scripts\python.exe"
os.environ["HADOOP_HOME"] = r"D:\window\corsoPyData\hadoop-3.4.2"
os.environ['PATH'] = os.environ['HADOOP_HOME'] + r'\bin;' + os.environ['PATH']


# Creazione SparkSession
spark = SparkSession.builder \
    .appName("Pipeline_PySpark") \
    .master("local[*]") \
    .getOrCreate()

# Impostazione logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("PipelineLogger")

try:
    # Lettura dataset grande simulato
    data_large = [(i, i % 10, i*2) for i in range(1, 1000000)]
    columns_large = ["id", "categoria", "valore"]
    df = spark.createDataFrame(data_large, columns_large)
    logger.info("Dataset caricato correttamente")

    # Trasformazione: aggiungiamo colonna "valore_raddoppiato"
    df_transformed = df.withColumn("valore_raddoppiato", col("valore") * 2)
    logger.info("Trasformazione completata")

    # Aggregazione: somma e media per categoria
    df_agg = df_transformed.groupBy("categoria").agg(
        sum_("valore_raddoppiato").alias("somma_valore"),
        avg("valore_raddoppiato").alias("media_valore")
    )
    logger.info("Aggregazione completata")

    # Trigger azione per generare DAG e monitorare Spark UI
    df_agg.show()
    logger.info("Pipeline eseguita con successo. Controlla Spark UI su http://localhost:4040")

except Exception as e:
    logger.error(f"Errore durante l'esecuzione della pipeline: {e}")

# Esercizio 2
# Implementare logging dettagliato per ogni fase della pipeline, catturando eventuali errori
# e analizzando i log prodotti.

try:
    logger.info("Esecuzione fase 2: filtro categorie con valore medio > 1e6")
    df_filtered = df_agg.filter(col("media_valore") > 1e6)
    df_filtered.show()
    logger.info("Fase 2 completata correttamente")

except Exception as e:
    logger.error(f"Errore fase 2: {e}")

# Esercizio 3
# Usare le metriche di memoria e CPU dei nodi per identificare colli di bottiglia
# e proporre ottimizzazioni.

# Simulazione locale: visualizziamo le partizioni e il numero di task
num_partitions = df.rdd.getNumPartitions()
logger.info(f"Numero partizioni dataset: {num_partitions}")

# Ottimizzazione suggerita: ridistribuire il dataset
df_repart = df.repartition(20)  # esempio di aumento partizioni
logger.info(f"Dataset ridistribuito a {df_repart.rdd.getNumPartitions()} partizioni")

# Esercizio 4
# Misurare tempi di esecuzione delle aggregazioni e confrontarli
# con modifiche sulla suddivisione delle partizioni.

# Aggregazione originale
start_time = time.time()
df_agg.count()  # azione per trigger
end_time = time.time()
logger.info(f"Tempo aggregazione originale: {end_time - start_time:.4f} s")

# Aggregazione con partizioni aumentate
df_repart_agg = df_repart.groupBy("categoria").agg(
    sum_("valore").alias("somma_valore")
)
start_time = time.time()
df_repart_agg.count()
end_time = time.time()
logger.info(f"Tempo aggregazione con 20 partizioni: {end_time - start_time:.4f} s")

# Chiusura SparkSession
spark.stop()