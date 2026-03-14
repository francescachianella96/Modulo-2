import dask.dataframe as dd
import pandas as pd
import numpy as np

# esempio 1 - operazioni con dask

pdf = pd.DataFrame({
    "valore": np.random.randint(1, 100, 2_000_000),
    "categoria": np.random.choice(["A", "B", "C"], 2_000_000)
})

df = dd.from_pandas(pdf, npartitions=8)

media_per_categoria = df.groupby("categoria")["valore"].mean()
print(media_per_categoria.compute())

# esempio 2 - lettura e aggregazione dei file con dask

df = dd.read_csv("dati/vendite_*.csv")

totali = df.groupby("negozio")["importo"].sum().compute()
print (totali.head())

# esempio 3 - paralelizzazione con dask array

import dask.array as da
import time

x = np.random.random((10_000, 10_000))
dx = da.from_array(x, chunks=(1000, 1000))

t1 = time.time()
risultato = (dx + dx.T - dx.mean(axis=0)).mean().compute()
t2 = time.time()

print ("Risultato:", risultato)
print (f"Tempo di esecuzione:{t2 -t1:.3f} s")