#Esempio 1
from pyspark.sql import SparkSession
import os

os.environ["PYSPARK_PYTHON"] = r"D:\window\corsoPyData\corsoB\venv\Scripts\python.exe"
os.environ["PYSPARK_DRIVER_PYTHON"] = r"D:\window\corsoPyData\corsoB\venv\Scripts\python.exe"
os.environ['HADOOP_HOME'] = r'D:\window\corsoPyData\hadoop-3.4.2'
os.environ['PATH'] = os.environ['HADOOP_HOME'] + r'\bin;' + os.environ['PATH']


spark = SparkSession.builder.appName("PartitionExample").getOrCreate()

# Creazione DataFrame
data = [(i, i%3) for i in range(1_000_000)]
df = spark.createDataFrame(data, ["valore", "categoria"])

print("Numero partizioni iniziali:", df.rdd.getNumPartitions())

# Repartition per bilanciare il carico
df_repart = df.repartition(12, "categoria")
print("Numero partizioni dopo repartition:", df_repart.rdd.getNumPartitions())

#Esempio 2
# Cache DataFrame
df_cached = df_repart.cache()

# Prima azione (materializza il cache)
df_cached.count()

# Operazione successiva più veloce grazie al caching
totale_per_categoria = df_cached.groupBy("categoria").sum("valore")
totale_per_categoria.show()

#Esempio 3
small_df = spark.createDataFrame([(0,"A"), (1,"B"), (2,"C")], ["key", "label"])

from pyspark.sql.functions import broadcast

joined_df = df_repart.join(broadcast(small_df), df_repart.categoria == small_df.key)
joined_df.show()