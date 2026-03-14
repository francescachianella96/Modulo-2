# Esercizio  1 
# Leggere dataset di grandi dimensioni utilizzando chunksize e calcolare
# statistiche progressive su ogni blocco

import pandas as pd
import numpy as np

# creazione db di grandi dimensioni ed esportazione in csv

N = 1_000_000
np.random.seed(42)

df = pd.DataFrame({
    "id": np.arange(1, N+1),
    "categoria": np.random.choice(["A", "B", "C", "D"], N),
    "valore": np.random.uniform(10,1000,N),
    "data": pd.date_range("2020-01-01", periods=N, freq="H")
})

df.to_csv("dati_grandi.csv", index=False)

# lettura a chunk e calcolo stastistiche progressive

chunks = pd.read_csv("dati_grandi.csv", chunksize=100_000)

somma_tot = 0
conteggio_tot = 0
somma_quad_tot = 0

for chunk in chunks:
    somma_tot += chunk["valore"].sum()
    conteggio_tot += chunk["valore"].count()
    somma_quad_tot += (chunk["valore"]**2).sum()

media_progressiva = somma_tot / conteggio_tot
varianza = (somma_quad_tot / conteggio_tot) - (media_progressiva**2)
dev_std = np.sqrt(varianza)

print("Media:", media_progressiva)
print("Dev std:", dev_std)

# Esercizio 2 
# convertire un DataFrame in formato Parquet e confrontare i tempi di lettura rispetto al csv

df_parquet = df.to_parquet("df.parquet.gzip", compression="gzip")
pd.read_parquet("df.parquet.gzip")

import time

start = time.time()
pd.read_csv("dati_grandi.csv")
print("Tempo CSV:", time.time() - start)

start = time.time()
pd.read_parquet("df.parquet.gzip")
print("Tempo Parquet:", time.time() - start)

# Esercizio 3
# Ottimizzare i tipi di dato in un DataFrame per ridurre l'uso di memoria

df["categoria"] = df["categoria"].astype("category")
df["id"] = pd.to_numeric(df["id"], downcast="integer")
df["valore"] = pd.to_numeric(df["valore"], downcast="float")

print(df.info(memory_usage="deep"))

# Esercizio 4 
# riprodurre le stesse operazioni con Dask 

import dask.dataframe as dd

df_dask = dd.read_csv("dati_grandi.csv")

media = df_dask["valore"].mean().compute()
dev_std = df_dask["valore"].std().compute()

print("Media:", media)
print("Dev std:", dev_std)

df_dask.describe().compute()