# Esercizio 1 
# carica un grande file csv con dask e calcola una statistica aggregata distribuita confrontandola con pandas
import pandas as pd
import time
import dask.dataframe as dd

t1 = time.time()

df_pandas = pd.read_csv("bigdata.csv")
pandas_media = df_pandas["valore"].mean()

t2 = time.time()

t3 = time.time()

df_dask= dd.read_csv("bigdata.csv")
dask_media = df_dask["valore"].mean().compute()

t4 = time.time()

print(f"Pandas: {t2 - t1:.3f}s | Dask: {t4- t3:.3f}s")

# Esercizio 2
# Salvare il file in formato parquet e verificare la differenza nel tempo di lettura rispetto al csv

df_dask.to_parquet("bigdata_parquet", compression="snappy")

import time

# tempo lettura CSV
t1 = time.time()
df_csv = dd.read_csv("bigdata.csv")
df_csv = df_csv.compute()
t2 = time.time()

# tempo lettura Parquet
t3 = time.time()
df_parquet = dd.read_parquet("bigdata_parquet")
df_parquet = df_parquet.compute()
t4 = time.time()

print(f"Lettura CSV: {t2 - t1:.3f}s")
print(f"Lettura Parquet: {t4 - t3:.3f}s")

# # Esercizio 3
# # Integrare Dask con Scikit-learn per creare una pipeline di preprocessing su dati di grandi dimensioni, 
# # confrontando i tempi equivalenti con pandas

# from sklearn.preprocessing import StandardScaler
# from sklearn.pipeline import Pipeline
# import dask_ml.preprocessing as dpp

# # dataframe Dask
# df = dd.read_csv("bigdata.csv")

# X = df[["valore"]]

# pipeline = Pipeline([
#     ("fillna", dpp.SimpleImputer(strategy="mean")),
#     ("scaler", dpp.StandardScaler())
# ])

# t1 = time.time()

# X_scaled = pipeline.fit_transform(X)

# result = X_scaled.compute()

# t2 = time.time()

# print("Tempo preprocessing con Dask:", t2 - t1)

# from sklearn.impute import SimpleImputer

# df_pd = pd.read_csv("bigdata.csv")

# X_pd = df_pd[["valore"]]

# pipeline_pd = Pipeline([
#     ("fillna", SimpleImputer(strategy="mean")),
#     ("scaler", StandardScaler())
# ])

# t1 = time.time()

# X_scaled_pd = pipeline_pd.fit_transform(X_pd)

# t2 = time.time()

# print("Tempo preprocessing con Pandas:", t2 - t1)

# Esercizio 4 - visualizzare il task graph di una computazione Dask ed interpretare la struttura

df = dd.read_csv("bigdata.csv")

media = df["valore"].mean()

media.visualize()