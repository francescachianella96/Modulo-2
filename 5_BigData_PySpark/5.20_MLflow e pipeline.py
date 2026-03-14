import os

os.environ["PYSPARK_PYTHON"] = r"D:\window\corsoPyData\corsoB\venv\Scripts\python.exe"
os.environ["PYSPARK_DRIVER_PYTHON"] = r"D:\window\corsoPyData\corsoB\venv\Scripts\python.exe"
os.environ["HADOOP_HOME"] = r"D:\window\corsoPyData\hadoop-3.4.2"
os.environ['PATH'] = os.environ['HADOOP_HOME'] + r'\bin;' + os.environ['PATH']

# Esempio 1 — Pipeline ML con tracciamento MLflow
import mlflow
from pyspark.sql import SparkSession
from pyspark.ml.feature import VectorAssembler
from pyspark.ml.regression import LinearRegression
from pyspark.ml import Pipeline

spark = SparkSession.builder.appName("MLflowPySparkDemo").getOrCreate()

# Lettura dataset
df = spark.read.csv("dataset.csv", header=True, inferSchema=True)


# Definizione pipeline
assembler = VectorAssembler(inputCols=["valore", "quantita"], outputCol="features")
lr = LinearRegression(featuresCol="features", labelCol="target")
pipeline = Pipeline(stages=[assembler, lr])

# Tracciamento con MLflow
with mlflow.start_run():
    model = pipeline.fit(df)
    predictions = model.transform(df)
    mlflow.log_param("features", ["valore", "quantita"])
    mlflow.log_metric("rmse", predictions.selectExpr("sqrt(avg((target - prediction)*(target - prediction))) as rmse").collect()[0]["rmse"])
    mlflow.spark.log_model(model, "modello_lineare")


# Esempio 2 — Tracciamento di più esperimenti
for lr_reg in [0.1, 0.01, 0.001]:
    with mlflow.start_run():
        lr = LinearRegression(featuresCol="features", labelCol="target", regParam=lr_reg)
        pipeline = Pipeline(stages=[assembler, lr])
        model = pipeline.fit(df)
        mlflow.log_param("regParam", lr_reg)
        mlflow.log_metric("rmse", predictions.selectExpr("sqrt(avg((target - prediction)*(target - prediction))) as rmse").collect()[0]["rmse"])

# Esempio 3 — Integrazione cloud e artefatti

# Impostiamo MLflow in modalità "locale"
mlflow.set_tracking_uri("mlruns_local")

with mlflow.start_run():
    mlflow.spark.log_model(model, artifact_path="modello_distribuito")
