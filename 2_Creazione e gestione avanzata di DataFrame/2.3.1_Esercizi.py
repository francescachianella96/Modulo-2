# Esercizio 1
# Crea un multindex con due livelli (città, prodotto) e aseegna vendite inventate.
# Stampa tutte le vendite di Milano

import pandas as pd

index = pd.MultiIndex.from_tuples([
    ("Milano", "Pizza"),
    ("Milano", "Pasta"),
    ("Roma", "Pasta")])

names = ["Città, Prodotto"]
df_1 = pd.DataFrame({"Vendite": [100, 200, 80]}, index=index)
# print ("Tutte le vendite di Milano:", df_1.loc["Milano"])

# Esercizio 2
# Crea un multindex da prodotto cartesiano con 2 città, 3 prodotti e 2 mesi. 
# Genera dati casuali e calcola la somma per città e media prodotto

import numpy as np

città = ["Roma", "Milano"]
prodotti = ["Pizza", "Pasta"]
mesi = ["Gennaio", "Febbraio"]

index = pd.MultiIndex.from_product([città, prodotti, mesi], names=["Città", "Prodotto", "Mese"])
np.random.seed(42)
df_2 = pd.DataFrame({"Vendite": np.random.randint(50, 200, size=len(index))}, index=index)

# print("Somma vendite per città:\n", df_2.groupby(level="Città").sum(), "\n")
# print("Media vendite per prodotto:\n", df_2.groupby(level="Prodotto").mean(), "\n")

# Esercizio 3
# Crea un multindex con 3 livelli (Città, Negozio, Trimestre).
# Genera vendite casuali e: estrai tutte le vendite del trimestre Q2, scambia i livelli Città e trimestre
# riporta il livello Negozio a colonna e calcola la media per città

index = pd.MultiIndex.from_tuples(
    [
        ("Roma", "Negozio1", "Q1"),
        ("Roma", "Negozio1", "Q2"),
        ("Milano", "Negozio2", "Q1"),
        ("Milano", "Negozio1", "Q3"),
    ],
    names=["Città", "Negozio", "Trimestre"]
)

df_3 = pd.DataFrame({"Vendite": [100, 120, 60, 150]}, index=index)

# print("Vendite Q2 in tutte le città:\n", df_3.xs("Q2", level="Trimestre"), "\n")

df_swapped = df_3.swaplevel("Città", "Trimestre").sort_index()
# print("Livelli scambiati:\n", df_swapped, "\n")

df_reset = df_3.reset_index(level="Negozio")
# print("Negozio come colonna:\n", df_reset, "\n")

# print("Media vendite per città:\n", df_3.groupby(level="Città").mean(), "\n")

# Esercizio 4
# Crea un multindex con 4 livelli (Regione, Città, Prodotto, Mese).
# Genera dati casuali ed estrai solo i dati della regione nord, calcola la somma per ogni mese
# ordina l'indice per prodotto, riporta due livelli a colonna e trova il prodotto più venduto in ogni città

regioni = ["Nord", "Centro"]
città = ["Milano", "Roma"]
prodotti = ["Pizza", "Pasta"]
mesi = ["Gennaio", "Febbraio"]

index = pd.MultiIndex.from_product([regioni, città, prodotti, mesi],
                                   names=["Regione", "Città", "Prodotto", "Mese"])

np.random.seed(123)
df = pd.DataFrame({"Vendite": np.random.randint(50, 300, size=len(index))}, index=index)

print("Somma per mese di regione nord:\n", df.groupby(level=["Regione","Mese"]).mean(), "\n")

df_reset = df.reset_index(level="Prodotto")
print("Prodotto come colonna:\n", df_reset.head(), "\n")

