#Esempio 1
from pyspark.sql import SparkSession
from pyspark.sql.functions import count

spark = SparkSession.builder.appName("TransformationAction").getOrCreate()

dati = [("A", 10), ("B", 20), ("A", 15), ("B", 25), ("C", 30)]
df = spark.createDataFrame(dati, ["categoria", "valore"])

# Transformation: filtraggio dei dati
df_filtrato = df.filter(df["valore"] > 15)

# Action: esecuzione effettiva del calcolo
conteggio = df_filtrato.count()
print("Numero di record con valore > 15:", conteggio)

#Esempio 2
from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder.appName("LazyEvaluation").getOrCreate()

df = spark.read.csv("dati/vendite.csv", header=True, inferSchema=True)

# Sequenza di transformations
df2 = df.filter(col("prezzo") > 100)
df3 = df2.select("categoria", "prezzo")
df4 = df3.groupBy("categoria").sum("prezzo")

# Solo qui Spark esegue davvero il DAG
df4.show()

#Esempio 3
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("NarrowWide").getOrCreate()

dati = [(1, "A"), (2, "B"), (3, "A"), (4, "C")]
df = spark.createDataFrame(dati, ["id", "categoria"])

# Narrow transformation
df_mappato = df.withColumn("id_doppio", df["id"] * 2)

# Wide transformation (richiede shuffle)
df_raggruppato = df_mappato.groupBy("categoria").count()

df_raggruppato.show()