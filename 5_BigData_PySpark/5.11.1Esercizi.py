# Esercizio 1
# Caricare un dataset CSV aziendale in Spark SQL, creare una tabella temporanea
# e scrivere query per calcolare aggregazioni per categoria e regione.

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, avg, sum
import numpy as np
import pandas as pd
import os
os.environ["PYSPARK_PYTHON"] = r"D:\window\corsoPyData\corsoB\venv\Scripts\python.exe"
os.environ["PYSPARK_DRIVER_PYTHON"] = r"D:\window\corsoPyData\corsoB\venv\Scripts\python.exe"
os.environ["HADOOP_HOME"] = r"D:\window\corsoPyData\hadoop-3.4.2"
os.environ['PATH'] = os.environ['HADOOP_HOME'] + r'\bin;' + os.environ['PATH']


# Avvio SparkSession
spark = SparkSession.builder \
    .appName("EsercizioSparkSQL") \
    .master("local[*]") \
    .getOrCreate()

# Creazione CSV di esempio aziendale
import pandas as pd



df_pd = pd.DataFrame({
    "categoria": ["Elettronica","Cibo","Abbigliamento","Giochi"]*250_000,
    "regione": ["Nord","Sud","Est","Ovest"]*250_000,
    "vendite": np.random.randint(10, 1000, 1_000_000)   # <- qui usiamo np.random
})

df_pd.to_csv("vendite_aziendali.csv", index=False)

# Lettura CSV con Spark
df_spark = spark.read.csv("vendite_aziendali.csv", header=True, inferSchema=True)

# Creazione tabella temporanea
df_spark.createOrReplaceTempView("vendite")

# Aggregazioni con Spark SQL
query = """
SELECT categoria, regione, 
       COUNT(*) as num_transazioni,
       SUM(vendite) as totale_vendite,
       AVG(vendite) as media_vendite
FROM vendite
GROUP BY categoria, regione
ORDER BY totale_vendite DESC
"""

df_agg = spark.sql(query)
df_agg.show(10)

# Esercizio 2
# Integrare dati da un database PostgreSQL e da file Parquet locali,
# generando un report unificato con Spark SQL.

# Simuliamo dati PostgreSQL con un DataFrame Spark
# In locale senza DB reale, useremo df_spark_pg simulando un database
df_spark_pg = spark.createDataFrame([
    ("Elettronica","Nord", 1200),
    ("Cibo","Sud", 800),
    ("Abbigliamento","Est", 600),
    ("Giochi","Ovest", 400)
], ["categoria","regione","bonus"])

df_spark_pg.createOrReplaceTempView("bonus_pg")

# Salvataggio dataset vendite in Parquet
parquet_file = "vendite_parquet"
df_spark.write.mode("overwrite").parquet(parquet_file)

# Lettura Parquet
df_parquet = spark.read.parquet(parquet_file)
df_parquet.createOrReplaceTempView("vendite_parquet")

# Report unificato usando SQL join tra vendite e bonus
report_query = """
SELECT v.categoria, v.regione,
       SUM(v.vendite) as totale_vendite,
       AVG(v.vendite) as media_vendite,
       COALESCE(b.bonus, 0) as bonus
FROM vendite_parquet v
LEFT JOIN bonus_pg b
ON v.categoria = b.categoria AND v.regione = b.regione
GROUP BY v.categoria, v.regione, b.bonus
ORDER BY totale_vendite DESC
"""

df_report = spark.sql(report_query)
df_report.show(10)

# Esercizio 3
# Testare performance di query complesse usando formati diversi
# (CSV vs Parquet) e confrontare i tempi di esecuzione su cluster locale.

import time

# Lettura CSV
start_csv = time.time()
df_csv = spark.read.csv("vendite_aziendali.csv", header=True, inferSchema=True)
df_csv.createOrReplaceTempView("vendite_csv")
spark.sql("""
SELECT categoria, regione, SUM(vendite) as totale_vendite
FROM vendite_csv
GROUP BY categoria, regione
""").collect()
end_csv = time.time()
print(f"Tempo query CSV: {end_csv - start_csv:.3f} s")

# Lettura Parquet
start_parquet = time.time()
df_parq = spark.read.parquet(parquet_file)
df_parq.createOrReplaceTempView("vendite_parquet2")
spark.sql("""
SELECT categoria, regione, SUM(vendite) as totale_vendite
FROM vendite_parquet2
GROUP BY categoria, regione
""").collect()
end_parquet = time.time()
print(f"Tempo query Parquet: {end_parquet - start_parquet:.3f} s")

# Stop SparkSession
spark.stop()