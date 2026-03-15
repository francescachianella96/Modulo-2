# ESERCIZIO 1: Ingestion e Limiti di Memoria (Pandas vs Dask)

# importazione librerie

import pandas as pd
import dask.dataframe as dd
import os

# # parte 1 - Pandas

# sistemazione lettura da file jsonl

absolute_path = os.path.dirname(__file__)
relative_path = r"data_local\json"
full_path = os.path.join(absolute_path, relative_path)

# # ciclo for per leggere e calcolare la somma

# amount = 0

# for i in range(0, 5):
#     print(f"Importazione del file {i}...")
#     df = pd.read_json(rf"{full_path}\transactions_part_000{i}.jsonl", lines=True)
#     amount += df["amount"].sum()
#     print(f"File {i} letto con successo!")

# print(f"Il totale dei valori è: {round(amount, 2)}")

# # parte 2 - Dask

# # lettura di tutti i file con Dask
# df_dask = dd.read_json(f"{full_path}\\*.jsonl", lines=True)

# # raggruppamento per region_id e calcolo della somma
# result = df_dask.groupby("region_id")["amount"].sum().compute()

# print(f"Il totale dei valori con Dask è: {round(result, 2)}")

# ESERCIZIO 2: Pipeline ETL con PySpark
import os
from pyspark.sql import SparkSession
import glob

# impostazioni delle versioni di Java, python e Hadoop per PySark
os.environ["JAVA_HOME"] = r"C:\Program Files\Eclipse Adoptium\jdk-17.0.18.8-hotspot"
os.environ["PATH"] = os.environ["JAVA_HOME"] + r"\bin;" + os.environ["PATH"]

os.environ["PYSPARK_PYTHON"] = r"C:\Users\chian\Desktop\Programmi Python\Modulo-2\venv\Scripts\python.exe"
os.environ["PYSPARK_DRIVER_PYTHON"] = r"C:\Users\chian\Desktop\Programmi Python\Modulo-2\venv\Scripts\python.exe"

os.environ["HADOOP_HOME"] = r"C:\hadoop"
os.environ["PATH"] = os.path.join(os.environ["HADOOP_HOME"], "bin") + ";" + os.environ["PATH"]

# inizializzazione SparkSession
spark = SparkSession.builder \
    .appName("ETL_PySpark") \
    .config("spark.driver.memory", "4g") \
    .getOrCreate()

# cambio del path per la lettura dei file nella cartella
relative_path = r"data_local\parquet"
full_path = os.path.join(absolute_path, relative_path)
print(f"Il percorso completo è: {full_path}")

# lettura file singoli
df_customers = spark.read.parquet(rf"{full_path}\customers.parquet")
df_products = spark.read.parquet(rf"{full_path}\products.parquet")
df_regions = spark.read.parquet(rf"{full_path}\regions.parquet")

# lettura di tutti i transactions_batch usando con glob
transactions_files = glob.glob(rf"{full_path}\transactions_batch_*.parquet")
print(f"Trovati {len(transactions_files)} file transactions")

df_transactions = spark.read.parquet(*transactions_files)

# verfica della corretta lettura dei file e dei nomi delle colonne
df_customers.show(5)
df_products.show(5)
df_regions.show(5)
df_transactions.show(5)

# join transactions con prodotti su product_id
df_intermedio = df_transactions.join(df_products, on="product_id", how="left")

# join con regioni su region_id
df_full = df_intermedio.join(df_regions, on="region_id", how="left")

# dataframe finale con colonne richieste
df_finale = df_full.select("transaction_id", "region_name", "category", "amount", "year")

# salvataggio in formato Parquet partizionato per year
output_path = os.path.join(absolute_path, r"data_local\processed_sales")
df_finale.write.mode.overwritepartitionBy("year").parquet(output_path)

print("ETL completato con successo! I dati sono stati salvati in:", output_path)

# ESERCIZIO 3: Data Visualization (Reporting)

# calcolo del fatturato totale per categoria di prodotto
df_fatturato_categoria = df_finale.groupBy("category").sum("amount").withColumnRenamed("sum(amount)", "total_revenue")
df_fatturato_categoria.show()

# trasformazione in Pandas per visualizzazione con Saborn
df_fatturato_categoria_pd = df_fatturato_categoria.toPandas()

# importazione delle librerie
import seaborn as sns
import matplotlib.pyplot as plt 

# creazione del grafico a barre e visualizzazione a schermo
plt.figure(figsize=(10, 6))
sns.barplot(x="category", y="total_revenue", data=df_fatturato_categoria_pd)
plt.title("Fatturato Totale per Categoria di Prodotto")
plt.xlabel("Categoria di Prodotto")
plt.ylabel("Fatturato Totale")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# ESERCIZIO 4 (Bonus): Real-Time Streaming

# creazione di uno script che ascolta la cartella data_local/json/.

import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

# Percorso cartella da monitorare
absolute_path = os.path.dirname(__file__)
watch_folder = os.path.join(absolute_path, "data_local/json")

# Inizializzazione Spark
spark = SparkSession.builder \
    .appName("RealTime_Transactions") \
    .config("spark.driver.memory", "2g") \
    .getOrCreate()

class TransactionHandler(FileSystemEventHandler):
    def on_created(self, event):
        # Controlla se il file è un JSON
        if event.is_directory or not event.src_path.endswith(".json"):
            return
        
        print(f"Nuovo file rilevato: {event.src_path}")
        # Legge il nuovo file
        df = spark.read.json(event.src_path)
        
        # Calcola numero totale transazioni per regione
        counts = df.groupBy("region_id").count().orderBy("region_id")
        print("Conteggio transazioni aggiornato per regione:")
        counts.show(truncate=False)

# Impostazione dell'observer
observer = Observer()
event_handler = TransactionHandler()
observer.schedule(event_handler, watch_folder, recursive=False)

try:
    print(f"Avvio monitoraggio cartella: {watch_folder}")
    observer.start()
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    print("Interrotto dall'utente")
    observer.stop()
observer.join()