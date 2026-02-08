import pandas as pd
import numpy as np

# parte 1 - creazione dataset

ordini = pd.DataFrame({
    "OrdineID": np.arange(1,100_001),
    "ProdottoID": np.random.randint(1,21, 100_000),
    "ClienteID": np.random.randint(1,5_001, 100_000),
    "Quantità": np.random.randint(1,11, 100_000),
    "DataOrdine": pd.date_range("01-01-2000", "31-12-2025", periods=100_000)
})

prodotti = pd.DataFrame({
    "ProdottoID": np.arange(1,21),
    "Fornitore": np.random.choice(["Mario", "Luigi", "Peach"], 20),
    "Categoria": np.random.choice(["A", "B", "C", "D"], 20),
})

clienti = pd.DataFrame({
    "ClienteID": np.arange(1,5_001),
    "Regione": np.random.choice(["Nord", "Centro", "Sud"], 5_000),
    "Segmento": np.random.choice(["Elettronica", "Moda", "Accessori"], 5_000)
})

# mettere i dataset sotto forma dei tipi richiesti
ordini.to_csv("ordini.csv", index= False)
prodotti.to_json("prodotti.json", orient="records")
clienti.to_csv("clienti.csv", index= False)

# parte 2 - merge dei dataset

# lettura dei dataset con pandas
df_prodotti = pd.read_json("prodotti.json")
df_clienti = pd.read_csv("clienti.csv")
df_ordini = pd.read_csv("ordini.csv")

#merge
df = df_ordini.merge(df_prodotti, on="ProdottoID", how="left").merge(df_clienti, on="ClienteID", how="left")

# parte 3 - ottimizzazione

# printo le info del df per capire i tipi di dati usati
df.info()

# ottimizzazione
df["Categoria"] = df["Categoria"].astype("category")
df["Fornitore"] = df["Fornitore"].astype("category")
df["Segmento"] = df["Segmento"].astype("category")
df["Regione"] = df["Regione"].astype("category")
df["Quantità"] = df["Quantità"].astype("int16")
df["ProdottoID"] = df["ProdottoID"].astype("int16")
df["DataOrdine"] = pd.to_datetime(df["DataOrdine"])

# per verificare la memoria effettivamente usata in un progetto reale
df.info(memory_usage="deep")

# parte 4 – creare colonne e filtrare i dati

# aggiunta colonna Prezzo
df["Prezzo"] = np.random.uniform(1.50, 100.00, size=100_000)

# creazione colonna con operazione vettoriale
df["ValoreTotale"] = df["Prezzo"]*df["Quantità"]

# filtro con query
subset = df.query("ValoreTotale> 100 and Regione=='Nord'").copy()
print("Di seguito le principali info del db filtrato:\n", subset.head())