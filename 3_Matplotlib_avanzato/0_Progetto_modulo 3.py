# importazione librerie

import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import numpy as np
import seaborn as sns
import pandas as pd

# creazione database

np.random.seed(0)

vendite = np.random.uniform(1.50,100.50, 100)
quantità = np.random.randint(0,10, 100)

data = {
    "Order_date": pd.date_range("2023-01-01", "2025-01-31", periods=100),
    "Ship_date" : pd.date_range("2025-02-01", periods=100),
    "Category": np.random.choice(["Mobili", "Attrezzatura", "Decorazioni"], size=100),
    "Sub-category": np.random.choice(["Tavolo", "Sedie", "Martello", "Chiodi", "Tovaglia", "Tovaglioli"], size=100),
    "Sales": vendite,
    "Profit": vendite*quantità,
    "Region": np.random.choice(["Nord", "Centro-Nord", "Centro-Sud", "Sud", "Isole"], size=100),
    "State": np.random.choice(["Lombardia", "Veneto", "Piemonte", "Emilia-Romagna", "Toscana", "Umbria", "Lazio", "Campania", "Puglia", "Calabria", "Sicilia", "Sardegna"], size=100),
    "Quantity": quantità
    }

df = pd.DataFrame(data)

# visualizzare le righe del dataframe per verificare la correttezza e i tipi di dato
print("Queste sono le prime righe del dataframe e la sua struttura:\n")
df.info()

# conversione in datetime
df["Order_date"] = pd.to_datetime(df["Order_date"])
df["Ship_date"] = pd.to_datetime(df["Ship_date"])

# controllo valori nulli e duplicati
df["Quantity"] = df["Quantity"].replace(0, pd.NA)
df["Profit"] = df["Profit"].replace(0, pd.NA)
print (df.isna().sum())

# eliminazione valori nulli per pulizia db su un nuovo db
new_df = df.dropna()
print("\nPrime righe e struttura del DataFrame pulito:")
new_df.info()

new_df = new_df.copy()
new_df["Year"] = new_df["Order_date"].dt.year

print("\nDatatabase pulito e con colonna aggiunta:")
new_df.info()

# aggregazione per anno e calcolo
vendite_anno = new_df.groupby("Year")["Profit"].sum()
print ("\nLe vendite medie per giorno sono:")
print (vendite_anno)

top5 = new_df.groupby("Sub-category")["Quantity"].sum().sort_values(ascending=False).head(5)
print(top5)

# mappa interattiva delle vendite

analisi_anno = new_df.groupby("Year")[["Sales", "Profit"]].sum().reset_index()

fig = plt.figure(figsize=(16,10))

# ---- Grafico 1: Vendite e Profitto per Anno ----
plt.subplot(2,2,1)
sns.barplot(data=analisi_anno, x="Year", y="Sales")
plt.title("Vendite Totali per Anno")
plt.ylabel("Sales (€)")

# ---- Grafico 2: Profitto per Anno ----
plt.subplot(2,2,2)
sns.barplot(data=analisi_anno, x="Year", y="Profit")
plt.title("Profitto Totale per Anno")
plt.ylabel("Profit (€)")

# ---- Grafico 4: Distribuzione Vendite ----
plt.subplot(2,2,4)
sns.histplot(new_df["Sales"], kde=True)
plt.title("Distribuzione Vendite")

plt.tight_layout()
plt.show()