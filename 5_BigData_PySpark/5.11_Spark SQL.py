from pyspark.sql import SparkSession
from pyspark.sql.functions import count, col
import pandas as pd

spark = SparkSession.builder \
    .appName("SparkSQLExample") \
    .config("spark.jars", r"D:\window\corsoPyData\corsoB\mysql-connector-j-9.4.0\mysql-connector-j-9.4.0.jar") \
    .getOrCreate()

#esempio 1
# Creazione DataFrame
dati = [("A", 100), ("B", 200), ("A", 150), ("B", 250)]
df = spark.createDataFrame(dati, ["categoria", "valore"])

# Registrazione DataFrame come tabella temporanea
df.createOrReplaceTempView("vendite")

# Query SQL
result = spark.sql("SELECT categoria, SUM(valore) as totale FROM vendite GROUP BY categoria")
result.show()


#esempio 2
df = spark.read.csv("vendite_grandi.csv", header=True, inferSchema=True)

df.createOrReplaceTempView("vendite")

totale = spark.sql("""
    SELECT `città`, SUM(importo) AS `totale_città`
    FROM vendite
    GROUP BY `città`
""")
totale.show()



#esempio 3
df_db = spark.read.format("jdbc") \
    .option("url", "jdbc:mysql://127.0.0.1:3306/clienti") \
    .option("dbtable", "clienti") \
    .option("user", "root") \
    .option("password", "1234") \
    .option("driver", "com.mysql.cj.jdbc.Driver") \
    .load()


vendite = [
    {"cliente_id": 1, "città": "Roma", "importo": 50},
    {"cliente_id": 2, "città": "Milano", "importo": 75}
 ]

df_vendite = spark.createDataFrame(vendite)

df_db.createOrReplaceTempView("clienti")
df_vendite.createOrReplaceTempView("vendite")

report = spark.sql("""
SELECT c.nome, SUM(o.importo) as totale_ordini
FROM clienti c
JOIN vendite o ON c.id = o.cliente_id
GROUP BY c.nome
""")
report.show()