# Esercizio 1
# Creare un DataFrame con 10 righe e una colonna con valori numerici e alcuni Nan. 
# Sostituisci i valori mancanti con una costante, ad esempio 0.

import pandas as pd

numeri = {"Numeri": [10, None, 20, None, 30, None, 40, None, 50, None]}
df_num = pd.DataFrame (numeri)
df_num["Numeri"] = df_num["Numeri"].fillna(0)
print("\n DataFrame dopo la sostituzione dei NaN con 0:")
print (df_num)

# Esercizio 2
# Generare un DataFrame con 3 colonne numeriche e alcuni valori mancanti
# Sostituisci i valori mancanti della prima colonna con la media, della seconda con la mediana e la terza con la moda.

colonne = {
    "a": [10, None, 20, None, 30, None, 40, None, 50, None],
    "b": [10, None, 20, None, 30, None, 40, None, 50, None],
    "c": ["Cane", None, "Cane", None, "Cane", "Cane", "Gatto", "Gatto", "Gatto", None]
    }

df_col = pd.DataFrame(colonne)

df_col["a"] = df_col["a"].fillna(df_col["a"].mean())
df_col["b"] = df_col["b"].fillna(df_col["b"].median())
df_col["c"] = df_col["c"].fillna(df_col["c"].mode()[0])

print (df_col)

# Esercizio 3
# Usare KNN Imputer su un dataset con almeno due colonne numeriche con valori mancanti.
# Prova diversi valori di n-neighbors e confronta i risultati.

import numpy as np
from sklearn.impute import KNNImputer

test = {
    "a": [10, np.nan, 20, np.nan, 30, np.nan, 40, np.nan, 50, np.nan],
    "b": [10, np.nan, 20, np.nan, 30, np.nan, 40, np.nan, 50, np.nan],
    }

df = pd.DataFrame(test)

imputer = KNNImputer(n_neighbors=1)
df_imputed_1 = pd.DataFrame(imputer.fit_transform(df), columns=df.columns)
print (df_imputed_1)

imputer = KNNImputer(n_neighbors=2)
df_imputed_2 = pd.DataFrame(imputer.fit_transform(df), columns=df.columns)
print (df_imputed_2)

imputer = KNNImputer(n_neighbors=5)
df_imputed_5 = pd.DataFrame(imputer.fit_transform(df), columns=df.columns)
print (df_imputed_5)


