# Esercizio 1
# Crea un dask dataframe a partire da un file csv di grandi dimensioni e confronta 
# i tempi di calcolo della media con pandas e con dusk

import pandas as pd
import dask.dataframe as dd
import time

file = "grande_file.csv"

start = time.time()

df_pandas = pd.read_csv(file)
media_pandas = df_pandas["valore"].mean()

tempo_pandas = time.time() - start
print("Media Pandas:", media_pandas)
print("Tempo Pandas:", tempo_pandas)

start = time.time()

df_dask = dd.read_csv(file)

media_dask = df_dask["valore"].mean().compute()

tempo_dask = time.time() - start
print("Media Dask:", media_dask)
print("Tempo Dask:", tempo_dask)

# Esercizio 2 
# Leggere in parallelo più file csv e calcolare il totale annuale per categoria di prodotto
# visualizzando le partizioni gestite da dusk

df = dd.read_csv("vendite_*.csv")

# vedere quante partizioni gestisce Dask
print("Numero partizioni:", df.npartitions)

totali = df.groupby("categoria")["vendite"].sum()
risultato = totali.compute()

print(risultato)

# Esercizio 3
# Utilizzare Dask Array per generare un grande array di valori casuali e confrontare i tempi 
# di esecuzione tra Numpy e Dask su operazioni come somma, media e dev std

import numpy as np
import dask.array as da

N = 100000000

start = time.time()

arr_np = np.random.random(N)

somma = arr_np.sum()
media = arr_np.mean()
std = arr_np.std()

tempo_np = time.time() - start
print("Tempo NumPy:", tempo_np)

arr_dask = da.random.random(N, chunks=1000000)

somma = arr_dask.sum().compute()
media = arr_dask.mean().compute()
std = arr_dask.std().compute()

tempo_dask = time.time() - start
print("Tempo Dask:", tempo_dask)