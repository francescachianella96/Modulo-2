# Esercizio 1 
# Creare un dataset di grandi dimensioni e salvarlo sia in formato CSV che Parqut, 
# confrontando la dimensione dei file e la lettura

import pandas as pd
import numpy as np
import time

df = pd.DataFrame({
    "id": np.arange(1, 1001),
    "categoria": np.random.choice(["A", "B", "C"], 1000),
    "valore": np.random.uniform(10, 1000, 1000)
})

t1 = time.time()
df.to_csv("output.csv", index=False)
t2 = time.time()


t3 = time.time()
df.to_parquet("output.parquet", compression="snappy")
t4 = time.time()

print(f"Scrittura CSV: {t2 - t1:.3f}s | Scrittura Parquet: {t4- t3:.3f}s")

# Esercizio 2
# Salvare lo stesso dataset in formato ORC e confrontare il tempo di caricamento 
# con Parquet

import dask.dataframe as dd
import time
import pyarrow.orc as orc
import pyarrow as pa

df.to_orc("dataset_orc")

# lettura Parquet
t1 = time.time()
df_parquet = dd.read_parquet("dataset_parquet")
df_parquet.compute()
t2 = time.time()

# lettura ORC
t3 = time.time()
df_orc = dd.read_orc("dataset_orc")
df_orc.compute()
t4 = time.time()

print("Tempo lettura Parquet:", t2 - t1)
print("Tempo lettura ORC:", t4 - t3)


# Esercizio 3
# implementare una semplice architettura simulata con più file parquet, 
# leggendo solo alcune colonne specifiche per analisi mirate

df = dd.read_parquet("dati_parquet", columns=["categoria", "importo"])

totale_categoria = df.groupby("categoria")["importo"].sum()

risultato = totale_categoria.compute()

print(risultato)