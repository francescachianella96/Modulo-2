#Esempio 1
import pandas as pd
import numpy as np

n_righe = 5_000_000
n_colonne = 10

np.random.seed(42)
data = np. random.rand(n_righe, n_colonne)

colonne = [f"col_{i}" for i in range (n_colonne)]

df = pd.DataFrame(data, columns= colonne)

df["Categoria"] = np.random.choice(["A", "B", "C"], size=n_righe)

# Definiamo il percorso del CSV molto grande
file_path = "vendite_grandi.csv"

# Leggiamo il CSV a chunk di 100.000 righe
chunk_iter = pd.read_csv(file_path, chunksize=100_000)

# Elaboriamo ogni chunk separatamente con iterazione
for chunk in chunk_iter:
    media_valore = chunk["Prezzo"].mean()
    print("Media Prezzo Chunk:", media_valore)

#Esempio 2 - Aggregazione totale con chunk
somme_totali = 0
for chunk in pd.read_csv(file_path, chunksize=50_000):
    somme_totali += chunk["Quantità"].sum()
print("Quantità totale vendite:", somme_totali)

#Esempio 3
store = pd.HDFStore("vendite.h5")
chunksize = 50_000

for i in range(0, len(store["vendite"]), chunksize):
    chunk = store.select("vendite", start=i, stop=i+chunksize)
    media_prezzo = chunk["Prezzo"].mean()
    print(f"Chunk {i//chunksize + 1}: media Prezzo = {media_prezzo}")
store.close()

#Esempio 4
for chunk in pd.read_csv(file_path, chunksize=100_000):
    chunk_filtrato = chunk[chunk["Regione"] == "Nord"].copy()
    chunk_filtrato.to_parquet("vendite_nord.parquet", index=False, engine="pyarrow", mode="a")
