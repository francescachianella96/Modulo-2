# Esercizio 1
# creare un dataset di grandi dimensioni e ottimizzare i tipi di dato, 
# confrontando l'uso di memoria prima e dopo la conversione

import pandas as pd
import numpy as np

df = pd.DataFrame({
    "id": np.arange(3_000_000),
    "città": np.random.choice(["Roma", "Milano", "Napoli", "Torino", "Firenze"], 3_000_000),
    "vendite": np.random.uniform(10, 500, 3_000_000),
    "sconto": np.random.uniform(0, 0.3, 3_000_000)
})

print("Uso memoria iniziale (MB):", df.memory_usage(deep=True).sum() / 1e6)

df["città"] = df["città"].astype("category")
df["vendite"] = df["vendite"].astype("float32")
df["sconto"] = df["sconto"].astype("float32")

print("Uso memoria finale (MB):", df.memory_usage(deep=True).sum() / 1e6)

# Esercizio 2
# Leggere un file csv di grandi dimensioni in modalità chunk e calcolare una stistita aggregata 
# incrementale (media, somma, conteggio)

df.to_csv("dati_grandi.csv", index=False)
chunks = pd.read_csv("dati_grandi.csv", chunksize=100_000)

somma_tot = 0
conteggio_tot = 0
media_tot = 0

for chunk in chunks:
    somma_tot += chunk["vendite"].sum()
    conteggio_tot += chunk["vendite"].count()

media_tot = somma_tot / conteggio_tot

print("Somma:", somma_tot)
print("Conteggio:", conteggio_tot)
print("Media:", media_tot)

# Esercizio 3
# Integrare Pandas con Dask per eseguire un'operazione di groupby o aggregazione parallela
# confrontando i tempi di esecuzione

import time
import dask.dataframe as dd

start = time.time()
result_pandas = df.groupby("città")["vendite"].mean()

tempo_pandas = time.time() - start
print("Tempo Pandas:", tempo_pandas)
print(result_pandas)

df_dask = dd.read_csv("dati_grandi.csv")
start = time.time()
result_dask = df_dask.groupby("città")["vendite"].mean().compute()

tempo_dask = time.time() - start
print("Tempo Dask:", tempo_dask)
print(result_dask)

# Esercizio 4
# Salvare il dataset ottimizzato in formato parquet e confrontare la velocità con csv

df_parquet = df.to_parquet("df.parquet.gzip", compression="gzip")
pd.read_parquet("df.parquet.gzip")

import time

start = time.time()
pd.read_csv("dati_grandi.csv")
print("Tempo CSV:", time.time() - start)

start = time.time()
pd.read_parquet("df.parquet.gzip")
print("Tempo Parquet:", time.time() - start)