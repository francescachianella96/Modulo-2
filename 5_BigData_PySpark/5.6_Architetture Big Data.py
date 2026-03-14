import pandas as pd
import numpy as np

# esempio 1 - letura e scrittura file parquet

df = pd.DataFrame({
    "id": np.arange(1, 1001),
    "categoria": np.random.choice(["A", "B", "C"], 1000),
    "valore": np.random.uniform(10, 1000, 1000)
})

df.to_parquet("data_analistici.parquet", compression="snappy")

df_letto = pd.read_parquet("data_analistici.parquet")

print(df_letto.head())

# esempio 2 - confronto tra file csv e parquet

import time

df.pd.read_csv("dati_grandi.csv")

t1 = time.time()
df.to_csv("output.csv", index=False)
t2 = time.time()

t3 = time.time()
df.to_parquet("output.parquet", compression="snappy")
t4 = time.time()

print(f"Scrittura CSV: {t2 - t1:.3f}s | Scrittura Parquet: {t4- t3:.3f}s")

# esempio 3 - ORC

import pyarrow.orc as orc
import pyarrow as pa

df = pd.DataFrame({
    "prodottto": ["X", "Y", "Z"] * 4,
    "prezzo": [100, 150, 200] * 4,
    "vendite": [10, 20, 15] * 4
})

table = pa.Table.from_pandas(df)

with open("vendite.orc", "wb") as f:
    orc.write_table(table, f)