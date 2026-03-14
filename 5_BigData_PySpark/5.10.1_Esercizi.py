# Esercizio 1
# Creare un DataFrame Spark e applicare tre transformations
# (filter, select, withColumn) prima di un'action (.show()),
# per osservare la lazy evaluation in azione.

from pyspark.sql import SparkSession
from pyspark.sql.functions import col

# Avvio SparkSession
spark = SparkSession.builder \
    .appName("EsercizioTransformations") \
    .master("local[*]") \
    .getOrCreate()

# Creazione DataFrame Spark di esempio
data = [(i, i*10) for i in range(1, 101)]  # 100 righe
df = spark.createDataFrame(data, ["id", "valore"])

# Applicazione transformations (lazy)
df_transformed = (
    df.filter(col("valore") > 200)          # filter
      .select("id")                         # select
      .withColumn("id_squared", col("id")**2)  # withColumn
)

# Nessun calcolo avviene prima dell'action
print("DataFrame transformations creato. Lazy evaluation attiva.")
df_transformed.show()  # action -> qui Spark esegue tutto

# Esercizio 2
# Caricare un dataset CSV di grandi dimensioni e concatenare
# diverse transformations, verificando che l’esecuzione avvenga
# solo al momento dell'action finale.

import pandas as pd
import time

# Creazione CSV di esempio grande
csv_file = "big_dataset.csv"
df_pd = pd.DataFrame({
    "categoria": ["A", "B", "C", "D"] * 250_000,
    "valore": pd.np.random.randint(1, 100, 1_000_000)
})
df_pd.to_csv(csv_file, index=False)

# Lettura CSV con Spark
df_spark = spark.read.csv(csv_file, header=True, inferSchema=True)

# Concatenazione transformations (lazy)
df_spark_transformed = (
    df_spark.filter(col("valore") > 50)
            .withColumn("valore_doppio", col("valore") * 2)
            .select("categoria", "valore_doppio")
)

# Nessuna computazione avviene finché non chiamiamo un'action
start = time.time()
df_spark_transformed.count()  # action -> qui Spark esegue tutte le transformations
end = time.time()
print(f"Esecuzione action finale completata in {end - start:.3f} s")

# Esercizio 3
# Confrontare le prestazioni di una narrow transformation
# e di una wide transformation, osservando la differenza di tempo
# e di risorse impiegate.

# Narrow transformation (map/withColumn)
start = time.time()
df_narrow = df_spark.withColumn("valore_plus_1", col("valore") + 1)
df_narrow.count()  # action
end = time.time()
print(f"Tempo narrow transformation: {end - start:.3f} s")

# Wide transformation (groupBy + agg)
from pyspark.sql.functions import avg

start = time.time()
df_wide = df_spark.groupBy("categoria").agg(avg("valore").alias("avg_valore"))
df_wide.collect()  # action
end = time.time()
print(f"Tempo wide transformation: {end - start:.3f} s")

# Stop SparkSession
spark.stop()