import pandas as pd
import numpy as np

# creazione db di grandi dimensioni ed esportazione in csv

N = 1_000_000
np.random.seed(42)

df = ({
    "id": np.arange(1, N+1),
    "categoria": np.random.choice(["A", "B", "C", "D"], N),
    "valore": np.random.uniform(10,1000,N),
    "data": pd.date_range("2020-01-01", periods=N, freq="H")
})

df.to_csv("dati_grandi.csv", index=False)

# esempio 1 - lettura del csv in chunks

chunks = pd.read_csv("dati_grandi.csv", chunksize=100_000)

for chunk in chunks:
    media = chunk["valore"].mean()
    print(media)

# esempio 2 - convesione di dati

df["categoria"] = df["categoria"].astype("category")
df["id"] = df["id"].astype("int32")

print(df.info(memory_usage="deep"))

# esempio 3 - utilizzo Dask

import dask.dataframe as dd

df = dd.read_csv("dati_grandi.csv")
media = df["valore"].mean().compute()
print(media)