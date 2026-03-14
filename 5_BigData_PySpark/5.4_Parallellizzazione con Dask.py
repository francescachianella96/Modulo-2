import dask.dataframe as dd

# esempio 1 - lettura scv con dask

df = dd.read_csv("vendite_grandi.csv")

risultati = df.groupby("città")["importo"].mean().compute()

print (risultati.head())

# esempio 2 - lettura e conversione in formato parquet

df = dd.read_csv("transazioni.csv")

df.to_parquet("transazioni_parquet", compression="snappy")

# esempio 3 - confronto di tempi tra pandas e dask

import pandas as pd
import time

t1 = time.time()

df_pandas = pd.read_csv("bigdata.csv")
pandas_media = df_pandas["valore"].mean()

t2 = time.time()

t3 = time.time()

df_dask= dd.read_csv("bigdata.csv")
dask_media = df_dask["valore"].mean().compute()

t4 = time.time()

print(f"Pandas: {t2 - t1:.3f}s | Dask: {t4- t3:.3f}s")
