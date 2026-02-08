# Esercizio 1

# Consegna:
# Creare un CSV fittizio di 1 milione di righe con colonne: ID, Prodotto, Prezzo, Quantità, Regione.
# Leggerlo a chunk di 100.000 righe e calcolare la media dei prezzi per chunk.
# Stampare il massimo e minimo delle medie.

import pandas as pd
import numpy as np
from pathlib import Path

OUT_DIR = Path("bigdata_io_output")
OUT_DIR.mkdir(exist_ok=True)

# Creazione dataset fittizio (1 milione di righe)
n_rows = 1_000_000
np.random.seed(42)
prodotti = [f"Prodotto_{i}" for i in range(1, 101)]
regioni = ["Nord", "Sud", "Est", "Ovest"]

df = pd.DataFrame({
    "ID": np.arange(1, n_rows + 1),
    "Prodotto": np.random.choice(prodotti, n_rows),
    "Prezzo": np.round(np.random.uniform(5, 500, n_rows), 2),
    "Quantità": np.random.randint(1, 20, n_rows),
    "Regione": np.random.choice(regioni, n_rows)
})

csv_path = OUT_DIR / "vendite_1M.csv"
df.to_csv(csv_path, index=False)
print(f"File CSV creato: {csv_path}")

# Lettura a chunk
chunk_size = 100_000
price_means = []

for chunk in pd.read_csv(csv_path, chunksize=chunk_size):
    mean_price = chunk["Prezzo"].mean()
    price_means.append(mean_price)

print(f"Numero chunk: {len(price_means)}")
print(f"Media massima dei prezzi per chunk: {max(price_means):.2f}")
print(f"Media minima dei prezzi per chunk: {min(price_means):.2f}")

# Esercizio 2

# Consegna:
# Utilizzando HDF5, salvare lo stesso dataset in più chiavi (una per ciascuna Regione)
# e leggere solo un subset alla volta, calcolando la somma totale delle vendite (Prezzo * Quantità) per quella regione.

hdf_path = OUT_DIR / "vendite_regioni.h5"

# Salvataggio per regione in chiavi diverse
for regione in regioni:
    subset = df[df["Regione"] == regione]
    subset.to_hdf(hdf_path, key=regione, mode="a", format="table")
    print(f"Salvata regione '{regione}' ({len(subset)} righe)")

# Lettura di una sola regione e calcolo somma totale vendite
for regione in regioni:
    subset = pd.read_hdf(hdf_path, key=regione)
    subset["TotaleVendite"] = subset["Prezzo"] * subset["Quantità"]
    somma = subset["TotaleVendite"].sum()
    print(f"Somma totale vendite per {regione}: {somma:,.2f} €")

# Esercizio 3

# Consegna:
# Creare un dataset grande, filtrare le righe con Prezzo > 50 per ogni chunk
# e salvarle in un file Parquet finale con mode="a".
# Verificare la correttezza contando le righe finali e confrontando con il filtro applicato.

import os
parquet_path = OUT_DIR / "vendite_filtrate.parquet"

if parquet_path.exists():
    os.remove(parquet_path)

# Lettura chunk e salvataggio filtrato incrementale
total_filtered_rows = 0
for chunk in pd.read_csv(csv_path, chunksize=100_000):
    filtered = chunk[chunk["Prezzo"] > 50]
    total_filtered_rows += len(filtered)
    # append Parquet con pyarrow
    filtered.to_parquet(parquet_path, index=False, mode="a", engine="pyarrow")

print(f"Salvato Parquet incrementale con {total_filtered_rows:,} righe filtrate.")

# Verifica finale
df_parquet = pd.read_parquet(parquet_path)
print(f"Righe lette dal file Parquet finale: {len(df_parquet):,}")
print("Correttezza:", "✅ OK" if len(df_parquet) == total_filtered_rows else "❌ ERRORE")

# Esercizio 4

# Consegna:
# Implementare uno streaming simulato: leggere righe di un file CSV una per una
# usando un iteratore Python e calcolare la somma cumulativa della colonna Quantità.

def streaming_sum(file_path):
    total_qty = 0
    with open(file_path, "r", encoding="utf-8") as f:
        next(f)  # salta header
        for line in f:
            parts = line.strip().split(",")
            try:
                qty = int(parts[3])  # colonna Quantità
                total_qty += qty
            except (ValueError, IndexError):
                continue
    return total_qty

total = streaming_sum(csv_path)
print(f"Somma cumulativa Quantità (streaming simulato): {total:,}")