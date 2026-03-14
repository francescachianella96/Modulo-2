# esempio 1 - ETL distribuito in Spark

from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("ETL_Scalabile").getOrCreate()
df = spark.read.csv("bigdata.csv", header=True, inferSchema=True)

df_clean = df.dropna().withColumnRename("nome_cliente", "cliente")

df_clean.write.mode("overwrite").parquet("bigdata.csv")

# esempio 2 - pipeline completa con prefect 

from prefect import flow, task
import pandas as pd

@task
def estrai_dati(file_csv="vendite_grandi.csv"):
    print(f"Estrazione dei dai da: {file_csv}")
    df = pd.read_csv(file_csv)
    print(f"Estratti {len()} record")
    return df

@task
def trasforma_dati(df):
    print("Trasformazione dati...")
    df = df.dropna(subset=["città"])
    df["città"] = df["città"].str.upper
    print (f"Trasformazione completata. Record rimanenti: {len(df)}")
    return df

@task
def carica_dati(df, file_output="vendite_pulite.csv"):
    print (f"Caricamento dati su: {file_output}")
    df.to_csv(file_output, index=False)
    print (f"Dati salvati: {file_output}")
    return df

@flow(name = "Pipeline unica")
def pipeline_completa(file_csv="vendite_grandi.csv", file_output="vendite_pulite"):
    df_estratto = estrai_dati(file_csv)
    df_trasfromato = trasforma_dati(df_estratto)
    output = carica_dati(df_trasfromato, file_output)
    return output

if __name__ =="__main__":
    pipeline_completa