#Esempio 1
import pandas as pd
import numpy as np
import time

df = pd.DataFrame({
    "ID": np.arange(1_000_000),
    "Valore": np.random.rand(1_000_000),
    "Categoria": np.random.choice(["A", "B", "C", "D"], size=1_000_000)
})

df.to_csv("dati.csv", index=False)
df.to_parquet("dati.parquet", index=False)

start = time.time()
df_csv = pd.read_csv("dati.csv")
print("Tempo lettura CSV:", time.time() - start)

start = time.time()
df_parquet = pd.read_parquet("dati.parquet")
print("Tempo lettura Parquet:", time.time() - start)

#Esempio 2
df[df["Categoria"] == "A"].to_parquet("categoria_A.parquet", index=False)

df_A = pd.read_parquet("categoria_A.parquet")

media_valore = df_A["Valore"].mean()
print("Media Valore Categoria A:", media_valore)

#Esempio 3
subset = df[df["Valore"] > 0.99].copy()
subset.to_feather("subset_valore.feather")

start = time.time()
subset_letto = pd.read_feather("subset_valore.feather")
print("Tempo lettura Feather:", time.time() - start)

conteggio = subset_letto["Categoria"].value_counts()
print(conteggio)

#Esempio 4
df[df["Categoria"] == "A"].to_hdf("dati.h5", key="cat_A", mode="w")
df[df["Categoria"] == "B"].to_hdf("dati.h5", key="cat_B", mode="a")

mode="w"
mode="a"

cat_A = pd.read_hdf("dati.h5", key="cat_A")
media_valore_A = cat_A["Valore"].mean()
print("Media Valore Categoria A (HDF5):", media_valore_A)

prime_100 = pd.read_hdf("dati.h5", key="cat_A", where="index<100")
print(prime_100.head())