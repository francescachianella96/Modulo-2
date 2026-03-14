#Esempio 1
from pyspark.sql import SparkSession
import os


os.environ["PYSPARK_PYTHON"] = r"D:\window\corsoPyData\corsoB\venv\Scripts\python.exe"
os.environ["PYSPARK_DRIVER_PYTHON"] = r"D:\window\corsoPyData\corsoB\venv\Scripts\python.exe"
os.environ["HADOOP_HOME"] = r"D:\window\corsoPyData\hadoop-3.4.2"
os.environ['PATH'] = os.environ['HADOOP_HOME'] + r'\bin;' + os.environ['PATH']


spark = SparkSession.builder.appName("CloudIntegration").getOrCreate()

# Configurazione credenziali AWS
spark._jsc.hadoopConfiguration().set("fs.s3a.access.key", "ACCESS_KEY")
spark._jsc.hadoopConfiguration().set("fs.s3a.secret.key", "SECRET_KEY")
spark._jsc.hadoopConfiguration().set("fs.s3a.endpoint", "s3.amazonaws.com")

# Lettura dati CSV da S3
df = spark.read.csv("s3a://bucket-dati/input/vendite.csv", header=True, inferSchema=True)

# Trasformazione dati
df_grouped = df.groupBy("categoria").sum("quantita")

# Scrittura su S3 in formato Parquet
df_grouped.write.parquet("s3a://bucket-dati/output/vendite_per_categoria.parquet", mode="overwrite")

#Esempio 2
# Configurazione credenziali GCS
spark._jsc.hadoopConfiguration().set("google.cloud.auth.service.account.enable", "true")
spark._jsc.hadoopConfiguration().set("google.cloud.auth.service.account.json.keyfile", "/path/to/credenziali.json")

# Lettura file JSON da GCS
df_gcs = spark.read.json("gs://bucket-dati/input/clienti.json")

# Trasformazione semplice
df_gcs_filtered = df_gcs.filter(df_gcs.eta > 18)

df_gcs_filtered.show()

#Esempio 3
# Configurazione credenziali Azure
spark._jsc.hadoopConfiguration().set(
    "fs.azure.account.key.nomeaccount.blob.core.windows.net", "ACCESS_KEY"
)

# Lettura dati CSV locali
df_local = spark.read.csv("dati/clienti.csv", header=True, inferSchema=True)

# Scrittura dati su Azure Blob
df_local.write.csv("wasbs://container@nomeaccount.blob.core.windows.net/output/clienti_elaborati", mode="overwrite")