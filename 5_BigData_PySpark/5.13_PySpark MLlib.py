#Esempio 1
from pyspark.sql import SparkSession
from pyspark.ml import Pipeline
from pyspark.ml.feature import VectorAssembler, StandardScaler
from pyspark.ml.regression import LinearRegression

# Inizializzazione Spark
spark = SparkSession.builder.appName("MLlibPipeline").getOrCreate()

# Dataset di esempio
data = [(1, 10.0, 2.0), (2, 15.0, 3.0), (3, 20.0, 4.0)]
columns = ["id", "feature1", "feature2"]
df = spark.createDataFrame(data, columns)

# Creazione del vettore di feature
assembler = VectorAssembler(inputCols=["feature1", "feature2"], outputCol="features")
scaler = StandardScaler(inputCol="features", outputCol="scaledFeatures")

# Modello di regressione lineare
lr = LinearRegression(featuresCol="scaledFeatures", labelCol="feature2")

# Pipeline
pipeline = Pipeline(stages=[assembler, scaler, lr])

# Addestramento modello
model = pipeline.fit(df)

# Predizione
predictions = model.transform(df)
predictions.show()


#Esempio 2
from pyspark.ml.feature import StringIndexer, VectorAssembler
from pyspark.ml.classification import LogisticRegression
from pyspark.ml import Pipeline
from pyspark.sql import SparkSession

# Spark session
spark = SparkSession.builder.appName("MLExample").getOrCreate()

# Dataset di esempio
data = [("rosso", 1.0), ("blu", 0.0), ("rosso", 1.0)]
columns = ["colore", "label"]
df = spark.createDataFrame(data, columns)

# Trasformazione della variabile categorica
indexer = StringIndexer(inputCol="colore", outputCol="coloreIndex")

# Trasformazione in vettore per il modello ML
assembler = VectorAssembler(inputCols=["coloreIndex"], outputCol="features")

# Modello di classificazione
lr = LogisticRegression(featuresCol="features", labelCol="label")

# Pipeline completa
pipeline = Pipeline(stages=[indexer, assembler, lr])

# Addestramento e predizione
model = pipeline.fit(df)
predictions = model.transform(df)
predictions.show()