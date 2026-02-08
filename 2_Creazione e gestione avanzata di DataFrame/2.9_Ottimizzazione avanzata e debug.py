#Esempio 1
import pandas as pd
import numpy as np

# Creiamo un DataFrame grande
df = pd.DataFrame({
    "ID": np.arange(1_000_000),
    "Prezzo": np.random.rand(1_000_000)*100,
    "Categoria": np.random.choice(["A", "B", "C", "D"], size=1_000_000),
    "Quantità": np.random.randint(1, 100, size=1_000_000)
})

print("Memoria originale (MB):", df.memory_usage(deep=True).sum() / 1_048_576)

# Ottimizzazione dei tipi
df["Quantità"] = df["Quantità"].astype("int16")
df["Categoria"] = df["Categoria"].astype("category")
df["Prezzo"] = df["Prezzo"].astype("float32")

print("Memoria ottimizzata (MB):", df.memory_usage(deep=True).sum() / 1_048_576)

##Esempio 2
# Aggiungiamo una colonna con operazione vettoriale
df["ValoreTotale"] = df["Prezzo"] * df["Quantità"]

# Rimuoviamo colonne inutili in-place
df.drop(columns=["ID"], inplace=True)

# Filtraggio avanzato in-place con copia sicura
subset = df[df["ValoreTotale"] > 200].copy()

#Esempio 3
import time

start = time.time()
media_valore = subset["ValoreTotale"].mean()
end = time.time()
print("Media ValoreTotale:", media_valore)
print("Tempo calcolo:", end - start, "secondi")

print(subset.info(memory_usage="deep"))

#Esempio 4
# Simuliamo un file CSV enorme
df.to_csv("vendite_grandi.csv", index=False)

totale_valore = 0
for chunk in pd.read_csv("vendite_grandi.csv", chunksize=100_000):
    # Ottimizziamo tipi dentro ogni chunk
    chunk["Prezzo"] = chunk["Prezzo"].astype("float32")
    chunk["Quantità"] = chunk["Quantità"].astype("int16")
    chunk["ValoreTotale"] = chunk["Prezzo"] * chunk["Quantità"]
    totale_valore += chunk["ValoreTotale"].sum()
print("Valore totale vendite:", totale_valore)
