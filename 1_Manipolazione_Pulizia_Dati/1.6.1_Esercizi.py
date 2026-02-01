# Esercizio 1
# Crea una colonna di stringhe con nomi sporchi (spazi, maiuscole casuali). 
# Puliscila rendendo tutti i nomi minuscoli e senza spazi extra

import pandas as pd

nomi = {"Nomi": ["frANCesca", "giUliA ", " Gabriele", " IRENE "]}
df_nomi = pd.DataFrame(nomi)
df_nomi ["Nomi_puliti"] = df_nomi["Nomi"].str.strip().str.title()

print (df_nomi)

# Esercizio 2
# Genera un DataFrame con date di nascita in formato stringa. 
# Convertile in datetime e calcola l'età in anni di ogni individuo.

date = {"Data": ["2025-11-02", "2025-12-01", "2024-08-12", "2022-02-04"]}
df_date = pd.DataFrame(date)

df_date["Data"] = pd.to_datetime(df_date["Data"])

from datetime import date

oggi = pd.Timestamp(date.today())
df_date["Età"] = (oggi - df_date["Data"]).dt.days // 365
print (df_date)

# Esercizio 3
# Crea un dataset giornaliero di valori numerici su due mesi. 
# Usa .resample() per ottenere: media settimanale, massimo mensile e somma cumulata

import numpy as np

db = {"Valore": np.random.randint(0,100,40),
      "Data": pd.date_range("2025-01-01", "2025-01-03", periods=40)}

df = pd.DataFrame(db)
df.set_index("Data", inplace=True)

# media settimanale 
df_settimanale = df.resample("W").mean()
print (df_settimanale)

# massimo mensile 
df_max = df.resample("ME").max()
print (df_max)

# somma cumulativa
df["Somma_cumulata"] = df["Valore"].cumsum()
print (df)

# NB: in caso di grandi DB posso usarel solo head() per vedere se va perché stampa solo le prime 5 righe 