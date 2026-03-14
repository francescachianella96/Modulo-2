from pyspark.sql import SparkSession
from pyspark.sql.types import StructType, StructField, StringType, IntegerType

spark = SparkSession.builder.appName("JSONExample") \
    .config("spark.jars.packages", "org.apache.spark:spark-avro_2.13:4.0.1") \
    .getOrCreate()

# Definizione schema
schema = StructType([
    StructField("id", IntegerType(), True),
    StructField("nome", StringType(), True),
    StructField("categoria", StringType(), True),
    StructField("quantita", IntegerType(), True)
])

# Lettura file JSON
df_json = spark.read.schema(schema).json("prodotti.json")

# Operazioni Spark SQL
df_json.createOrReplaceTempView("prodotti")
totali = spark.sql("SELECT categoria, SUM(quantita) AS totale FROM prodotti GROUP BY categoria")
totali.show()

from pyspark.sql.functions import explode, col

# JSON con array di ordini per utente
df_nested = spark.read.option("multiline", True).json("ordini.json")

# Esplodere array per creare una riga per ogni ordine
df_exploded = df_nested.select("user_id", explode("ordini").alias("ordine"))
df_exploded = df_exploded.select("user_id", col("ordine.id").alias("ordine_id"), col("ordine.importo"))

df_exploded.show(10)

# Lettura file Avro
df_avro = spark.read.format("avro").load("prodotti.avro")

# Operazioni Spark SQL
df_avro.createOrReplaceTempView("prodotti_avro")
spark.sql("SELECT categoria, AVG(prezzo) AS prezzo_medio FROM prodotti_avro GROUP BY categoria").show()

# Scrittura di un nuovo file Avro
df_avro.write.format("avro").save("prodotti_avg.avro")