# creazione del database di partenza

import pandas as pd
import numpy as np

n = 10

np.random.seed = 3

data = {"Data": pd.date_range("2025-01-01", "2025-12-31", periods=n),
        "Codice_prodotto": np.random.choice(["C_01", "C_02", "C_03", "C_04", "C_05", "C_06", "C_07", "C_08", "C_09", "C_10"], size = n),
        "Vendite": [10, 15, 20, np.nan, 30, 35, 40, np.nan, 50, np.nan],
        "Prezzo_unitario": np.round(np.random.uniform(10, 100, n), 2)
}

# Parte 1 - Caricamento ed esplorazione dati

# lettura db con pandas
df = pd.DataFrame(data)

# visualizzare le prime righe, la struttura e statistiche descrittive

print("Queste sono le prime righe del dataframe e la sua struttura:")
df.info()

print("\nQueste sono le principali statistiche del database:")
print(df.describe())

# Parte 2 - Pulizia

# verifica quanti valori nulli ci sono per colonna
print (df.isna().sum())

# gestione valori mancanti, sostituzione con media
df["Vendite"] = df["Vendite"].fillna(df["Vendite"].mean())

# eliminazione duplicati
df = df.drop_duplicates()

# verifica correttezza tipi di dati
df["Data"] = pd.to_datetime(df["Data"])
df["Vendite"] = df["Vendite"].astype(np.int32)
df["Prezzo_unitario"] = df["Prezzo_unitario"].astype(np.float32)

# Parte 3 - Anslisi esplorativa

# vendite totali per prodotto
df_vendite = df.groupby("Codice_prodotto")["Vendite"].sum()
print ("\nLe vendite totali per prodotto sono:")
print (df_vendite)

# individuazione prodotto più e meno venduta
print ("\nIl prodotto più venduto è:")
print (df_vendite.idxmax())
print ("\nI prodotti meno venduti sono:")
print (df_vendite.idxmin())

# calcolo media vendita giornaliere
df_giorno = df.groupby("Data")["Vendite"].mean()
print ("\nLe vendite medie per giorno sono:")
print (df_giorno)


