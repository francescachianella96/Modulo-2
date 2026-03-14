# Esercizio 1
# Creare una pipeline PySpark con almeno tre trasformazioni e un modello ML,
# tracciando parametri e metriche su MLflow.

from pyspark.sql import SparkSession
from pyspark.ml.feature import VectorAssembler, StandardScaler
from pyspark.ml.regression import LinearRegression
from pyspark.ml import Pipeline
import mlflow
import mlflow.spark
import logging
import os

os.environ["PYSPARK_PYTHON"] = r"D:\window\corsoPyData\corsoB\venv\Scripts\python.exe"
os.environ["PYSPARK_DRIVER_PYTHON"] = r"D:\window\corsoPyData\corsoB\venv\Scripts\python.exe"
os.environ["HADOOP_HOME"] = r"D:\window\corsoPyData\hadoop-3.4.2"
os.environ['PATH'] = os.environ['HADOOP_HOME'] + r'\bin;' + os.environ['PATH']


# Creazione SparkSession
spark = SparkSession.builder \
    .appName("Pipeline_MLflow") \
    .master("local[*]") \
    .getOrCreate()

# Logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("MLPipelineLogger")

try:
    # Dataset simulato
    data = [(i, i*2, i*3, i%10) for i in range(1, 1000)]
    columns = ["feature1", "feature2", "feature3", "label"]
    df = spark.createDataFrame(data, columns)
    logger.info("Dataset creato correttamente")

    # Trasformazioni: VectorAssembler + StandardScaler
    assembler = VectorAssembler(inputCols=["feature1", "feature2", "feature3"], outputCol="features_vec")
    scaler = StandardScaler(inputCol="features_vec", outputCol="features")
    lr = LinearRegression(featuresCol="features", labelCol="label", maxIter=10)

    pipeline = Pipeline(stages=[assembler, scaler, lr])

    # Tracciamento MLflow
    mlflow.set_experiment("PySpark_ML_Pipeline")
    with mlflow.start_run(run_name="run_1"):
        mlflow.log_param("maxIter", 10)
        model = pipeline.fit(df)
        summary = model.stages[-1].summary
        mlflow.log_metric("rmse", summary.rootMeanSquaredError)
        mlflow.log_metric("r2", summary.r2)
        mlflow.spark.log_model(model, "pipeline_model")
        logger.info("Pipeline addestrata e tracciata su MLflow")

except Exception as e:
    logger.error(f"Errore nell'esecuzione dell'esercizio 1: {e}")

# Esercizio 2
# Addestrare lo stesso modello con almeno due configurazioni differenti dei parametri
# e confrontare le metriche tramite MLflow.

try:
    for max_iter in [10, 20]:
        with mlflow.start_run(run_name=f"run_maxIter_{max_iter}"):
            mlflow.log_param("maxIter", max_iter)
            lr2 = LinearRegression(featuresCol="features", labelCol="label", maxIter=max_iter)
            pipeline2 = Pipeline(stages=[assembler, scaler, lr2])
            model2 = pipeline2.fit(df)
            summary2 = model2.stages[-1].summary
            mlflow.log_metric("rmse", summary2.rootMeanSquaredError)
            mlflow.log_metric("r2", summary2.r2)
            mlflow.spark.log_model(model2, f"pipeline_model_maxIter_{max_iter}")
            logger.info(f"Run con maxIter={max_iter} completato")

except Exception as e:
    logger.error(f"Errore nell'esecuzione dell'esercizio 2: {e}")

# Esercizio 3
# Salvare un modello PySpark su storage locale/cloud e verificarne il caricamento

model_path = "models/pyspark_pipeline_model"
try:
    model.stages[-1].write().overwrite().save(model_path)
    logger.info(f"Modello salvato in {model_path}")

    # Verifica caricamento
    from pyspark.ml.regression import LinearRegressionModel
    loaded_model = LinearRegressionModel.load(model_path)
    logger.info("Modello ricaricato correttamente")

except Exception as e:
    logger.error(f"Errore nell'esercizio 3: {e}")

# Esercizio 4
# Misurare i tempi di addestramento su dataset di grandi dimensioni
# e loggarli su MLflow per analizzare le performance distribuite.

import time

try:
    # Dataset più grande
    large_data = [(i, i*2, i*3, i%10) for i in range(1, 100000)]
    df_large = spark.createDataFrame(large_data, columns)

    with mlflow.start_run(run_name="large_dataset_training"):
        start_time = time.time()
        model_large = pipeline.fit(df_large)
        end_time = time.time()
        elapsed_time = end_time - start_time
        mlflow.log_metric("training_time_seconds", elapsed_time)
        logger.info(f"Tempo addestramento dataset grande: {elapsed_time:.2f} s")

except Exception as e:
    logger.error(f"Errore nell'esercizio 4: {e}")

# Chiusura SparkSession
spark.stop()