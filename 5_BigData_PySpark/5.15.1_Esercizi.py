from pyspark.sql import SparkSession
from pyspark.sql.types import StructType, StructField, StringType, DoubleType
from pyspark.sql import Row
import os
os.environ['PYSPARK_PYTHON'] = r'D:\window\corsoPyData\corsoB\venv\Scripts\python.exe'
os.environ['PYSPARK_DRIVER_PYTHON'] = r'D:\window\corsoPyData\corsoB\venv\Scripts\python.exe'
os.environ["HADOOP_HOME"] = r"D:\window\corsoPyData\hadoop-3.4.2"
os.environ['PATH'] = os.environ['HADOOP_HOME'] + r'\bin;' + os.environ['PATH']


spark = SparkSession.builder \
    .appName("Esercizi Spark Locale") \
    .master("local[*]") \
    .getOrCreate()

# Creiamo cartelle se non esistono
os.makedirs("data", exist_ok=True)
os.makedirs("data/products_avro", exist_ok=True)


# Esercizio 1
# Creare un DataFrame Spark a partire da un file JSON di ordini complesso e calcolare la somma totale per utente.

# Creazione dati JSON di esempio
orders = [
    {"user_id": "u1", "order_id": "o1", "amount": 100.0},
    {"user_id": "u1", "order_id": "o2", "amount": 150.0},
    {"user_id": "u2", "order_id": "o3", "amount": 200.0},
    {"user_id": "u3", "order_id": "o4", "amount": 50.0}
]

orders_df = spark.createDataFrame(orders)
orders_df.write.mode("overwrite").json("data/orders.json")

# Lettura e aggregazione
df_orders = spark.read.json("data/orders.json")
df_orders.groupBy("user_id").sum("amount").withColumnRenamed("sum(amount)", "total_amount").show()

# Esercizio 2
# Leggere più file Avro contenenti prodotti con prezzi aggiornati e calcolare la media dei prezzi per categoria.

# Creazione dati Avro di esempio
products = [
    Row(product_id="p1", name="Prod1", category="CatA", price=10.0),
    Row(product_id="p2", name="Prod2", category="CatA", price=20.0),
    Row(product_id="p3", name="Prod3", category="CatB", price=30.0),
    Row(product_id="p4", name="Prod4", category="CatB", price=40.0)
]

products_df = spark.createDataFrame(products)
products_df.write.format("avro").mode("overwrite").save("data/products_avro/")

# Lettura Avro e calcolo media prezzi per categoria
df_products = spark.read.format("avro").load("data/products_avro/")
from pyspark.sql.functions import avg
df_products.groupBy("category").agg(avg("price").alias("avg_price")).show()

# Esercizio 3
# Modificare lo schema di un dataset Avro aggiungendo un campo opzionale e verificare come Spark gestisce la compatibilità con i dati esistenti.

# Schema aggiornato con campo opzionale "discount"
updated_schema = StructType([
    StructField("product_id", StringType(), True),
    StructField("name", StringType(), True),
    StructField("category", StringType(), True),
    StructField("price", DoubleType(), True),
    StructField("discount", DoubleType(), True)  # campo opzionale
])

# Lettura Avro con schema aggiornato
df_products_with_discount = spark.read.format("avro").schema(updated_schema).load("data/products_avro/")
df_products_with_discount.show()
df_products_with_discount.printSchema()