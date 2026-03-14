from pyspark.sql import SparkSession

# esempio 1 - creazione df con spark

# creazione di una spark session
# con il metodo get or create, se c'è viene richiamata, altrimenti creata
spark = SparkSession.builder.appName("EsempioPySpark").getOrCreate()

dati = [("Mario", 28), ("Luca", 35), ("Anna", 23)]

# creazione df con spark
df = spark.createDataFrame(dati, ["Nome", "Età"])

# mostrare i risultati in colonna con show()
df.show()

# esempio 2 - filtro su colonne

from pyspark.sql.functions import col

# il filtro è lazy, quindi viene scritto ma non eseguito
df_filtrato = df.filter(col("Età") > 25)
# con show() eseguiamo
df_filtrato.show()

# esempio 3 - lettura e aggregazione dati reali

# con inferSchema=True pyspark deduce automaticamente i tipi delle colonne
df_csv = spark.read.csv("vendite_grandi.csv", header=True, inferSchema=True)
totali = df_csv("città").sum("importo")
# in quqesto caso mostriamo solo i primi 5 risultati
totali.show(5)