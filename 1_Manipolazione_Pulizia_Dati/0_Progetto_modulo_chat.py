import pandas as pd

df = pd.read_csv("vendite.csv")

# verifica statistiche

df.head()
df.info()
df.describe()

# gestione valori mancanti

df.isna().sum()
df["Vendite"] = df["Vendite"].fillna(0)
df["Prezzo"] = df["Prezzo"].fillna(df["Prezzo"].mean())
df["Vendite"] = df["Vendite"].fillna(0)
df["Prezzo"] = df["Prezzo"].fillna(df["Prezzo"].mean())

# rimozione duplicati 

df = df.drop_duplicates()

# correzione dati 

df["Data"] = pd.to_datetime(df["Data"], errors="coerce")
df["Vendite"] = pd.to_numeric(df["Vendite"], errors="coerce")
df["Prezzo"] = pd.to_numeric(df["Prezzo"], errors="coerce")

# vendite totali per prodotto
vendite_totali = (
    df.groupby("Prodotto")["Vendite"]
      .sum()
      .sort_values(ascending=False)
)

vendite_totali

# prodotto più e meno venduto 

prodotto_piu_venduto = vendite_totali.idxmax()
prodotto_meno_venduto = vendite_totali.idxmin()

prodotto_piu_venduto, prodotto_meno_venduto

# vendite giornaliere

vendite_medie_giornaliere = (
    df.groupby("Data")["Vendite"]
      .sum()
      .mean()
)

vendite_medie_giornaliere

# media giornaliera per prodotto

media_giornaliera_prodotto = (
    df.groupby(["Prodotto", "Data"])["Vendite"]
      .sum()
      .groupby("Prodotto")
      .mean()
)

media_giornaliera_prodotto






