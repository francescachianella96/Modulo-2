# Esercizio 1
# Creare un pipeline MLlib su un dataset distribuito che includa VectorAssembler, StandardScaler e un modello di regressione logistica. Valutare le predizioni su nuovi dati.

from pyspark.sql import SparkSession
from pyspark.ml.feature import VectorAssembler, StandardScaler
from pyspark.ml.classification import LogisticRegression
from pyspark.ml import Pipeline
from pyspark.ml.evaluation import BinaryClassificationEvaluator
import os
os.environ['PYSPARK_PYTHON'] = r'D:\window\corsoPyData\corsoB\venv\Scripts\python.exe'
os.environ['PYSPARK_DRIVER_PYTHON'] = r'D:\window\corsoPyData\corsoB\venv\Scripts\python.exe'
os.environ["HADOOP_HOME"] = r"D:\window\corsoPyData\hadoop-3.4.2"
os.environ['PATH'] = os.environ['HADOOP_HOME'] + r'\bin;' + os.environ['PATH']


# Inizializza Spark
spark = SparkSession.builder.master("local[*]").appName("Esercizio1").getOrCreate()

# Esempio di dataset locale
data = [
    (0, 1.0, 2.0, 0),
    (1, 2.0, 1.0, 1),
    (2, 3.0, 4.0, 0),
    (3, 4.0, 3.0, 1)
]
columns = ["id", "feature1", "feature2", "label"]
df = spark.createDataFrame(data, columns)

# VectorAssembler per combinare le feature
assembler = VectorAssembler(inputCols=["feature1", "feature2"], outputCol="features_vector")

# StandardScaler per normalizzare le feature
scaler = StandardScaler(inputCol="features_vector", outputCol="features_scaled")

# Modello di regressione logistica
lr = LogisticRegression(featuresCol="features_scaled", labelCol="label")

# Pipeline
pipeline = Pipeline(stages=[assembler, scaler, lr])

# Split train/test
train_df, test_df = df.randomSplit([0.7, 0.3], seed=42)

# Fit pipeline
model = pipeline.fit(train_df)

# Predizioni
predictions = model.transform(test_df)
predictions.select("id", "features_scaled", "label", "prediction", "probability").show()

# Valutazione
evaluator = BinaryClassificationEvaluator(labelCol="label")
accuracy = evaluator.evaluate(predictions)
print(f"Accuracy: {accuracy}")

spark.stop()

# Esercizio 2
# Progettare una pipeline con almeno due trasformazioni di feature engineering su variabili categoriche e numeriche, seguite da un modello di classificazione K-means.

from pyspark.ml.feature import StringIndexer, OneHotEncoder
from pyspark.ml.clustering import KMeans

spark = SparkSession.builder.master("local[*]").appName("Esercizio2").getOrCreate()

# Dataset di esempio
data = [
    (0, "rosso", 1.0),
    (1, "blu", 2.0),
    (2, "verde", 3.0),
    (3, "rosso", 4.0)
]
columns = ["id", "colore", "valore"]
df = spark.createDataFrame(data, columns)

# Trasformazione 1: Indexing variabile categorica
indexer = StringIndexer(inputCol="colore", outputCol="colore_index")

# Trasformazione 2: One-hot encoding
encoder = OneHotEncoder(inputCol="colore_index", outputCol="colore_vec")

# Assembler finale
assembler = VectorAssembler(inputCols=["colore_vec", "valore"], outputCol="features")

# Modello KMeans
kmeans = KMeans(featuresCol="features", k=2)

# Pipeline
pipeline = Pipeline(stages=[indexer, encoder, assembler, kmeans])

# Fit e predizioni
model = pipeline.fit(df)
predictions = model.transform(df)
predictions.select("id", "colore", "valore", "prediction").show()

spark.stop()

# Esercizio 3
# Applicare cross-validation distribuita su un dataset di esempio per testare diverse combinazioni di parametri del modello, misurando l’accuracy o RMSE.

from pyspark.ml.tuning import ParamGridBuilder, CrossValidator
from pyspark.ml.evaluation import RegressionEvaluator

spark = SparkSession.builder.master("local[*]").appName("Esercizio3").getOrCreate()

# Dataset esempio
data = [
    (0, 1.0, 2.0),
    (1, 2.0, 3.0),
    (2, 3.0, 5.0),
    (3, 4.0, 7.0),
    (4, 5.0, 11.0)
]
columns = ["id", "feature", "label"]
df = spark.createDataFrame(data, columns)

# VectorAssembler
assembler = VectorAssembler(inputCols=["feature"], outputCol="features")

# Modello di regressione lineare
from pyspark.ml.regression import LinearRegression
lr = LinearRegression(featuresCol="features", labelCol="label")

# Pipeline
pipeline = Pipeline(stages=[assembler, lr])

# Param grid per cross-validation
paramGrid = ParamGridBuilder()\
    .addGrid(lr.regParam, [0.0, 0.1, 0.01])\
    .addGrid(lr.elasticNetParam, [0.0, 0.5, 1.0])\
    .build()

# Evaluator
evaluator = RegressionEvaluator(labelCol="label", predictionCol="prediction", metricName="rmse")

# CrossValidator
cv = CrossValidator(estimator=pipeline,
                    estimatorParamMaps=paramGrid,
                    evaluator=evaluator,
                    numFolds=3)

# Fit
cvModel = cv.fit(df)

# Miglior modello e predizioni
best_model = cvModel.bestModel
predictions = best_model.transform(df)
predictions.select("id", "features", "label", "prediction").show()

# RMSE
rmse = evaluator.evaluate(predictions)
print(f"RMSE: {rmse}")

spark.stop()