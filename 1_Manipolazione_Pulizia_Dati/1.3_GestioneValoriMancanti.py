# Esempio 1: sostituzione semplice

import pandas as pd

data = {
    "Nome": ["Anna", "Luca", "Marta", "Paolo"],
    "Età": [23, None, 29, 35],
    "Città": ["Roma", "Milano", None, "Torino"]
}

df = pd.DataFrame (data)

# verifica quanti valori nulli ci sono per colonna
print (df.isna().sum())

df["Età"] = df["Età"].fillna(df["Età"].mean())
df["Città"] = df["Città"].fillna("Sconosciuta")

print (df)

# Esempio 2: imputazione statistica avanzata

data = {
    "Reddito": [25000, 32000, None, 58000, None, 45000]
}

df = pd.DataFrame (data)

df["Reddito"] = df["Reddito"].fillna(df["Reddito"].median())
print (df)

# Esempio 3: imputazione con KNN imputer

import numpy as np
from sklearn.impute import KNNImputer

data = {
    "Altezza": [170, 165, np.nan, 180, 175],
    "Peso": [65, np.nan, 70, 80, 75]
}

df = pd.DataFrame(data)

# con n_neighbors = 2 vuol dire che va a prendere gli elementi più vicini per stimare i dati mancanti 

imputer = KNNImputer(n_neighbors=2)

# questo va ad applicare l'imputer in un dataframe e, per non perdere il nome delle colonne
df_imputed = pd.DataFrame(imputer.fit_transform(df), columns=df.columns)
print (df_imputed)