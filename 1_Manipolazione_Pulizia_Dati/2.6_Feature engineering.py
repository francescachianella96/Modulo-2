# Esempio 1 - Creazione di feature numeriche derivate

import pandas as pd

data = {
    "Altezza_cm": [170, 165, 180, 175],
    "Peso_kg": [65,70,80,75]
}

df = pd.DataFrame(data)

# creazione colonna IMC - feature derivata più significativa rispetto a solo peso o solo aletzza

df ["BMI"] = df["Peso_kg"] / (df["Altezza_cm"]/100)**2
# print (df)

# Esempio 2 - codifica di variabili categoriali

data = {
    "Colore": ["Rosso", "Blu", "Verde", "Rosso"],
    "Prezzo": [10,20,15,30]
}

df = pd.DataFrame(data)

df_encoded = pd.get_dummies(df, columns=["Colore"])

# il metodo get_dummies trasforma in binario la colonna colore. Da una colonna diventano 3.
# print (df_encoded)

# Esempio 3 - Feature temporali e interazioni

import numpy as np

data = {
    "Data": pd.to_datetime(["2023-01-01", "2023-02-15", "2023-03-20"]),
    "Vendite": [100,150,200]
}

df = pd.DataFrame(data)

df["Mese"] = df["Data"].dt.month
df["Vendite_log"] = df["Vendite"].apply(lambda x: np.log1p(x))
df["Mese*Vendite"] = df["Mese"] * df ["Vendite"]
print (df) 

# ----------------------Esempi corso------------------------------

#Esempio 1 – Pulizia + One-Hot Encoding + Pipeline
import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression

# Dataset simulato con valori mancanti
data = {
    "Età": [25, None, 40, 35, None],
    "Reddito": [2000, 3000, None, 4000, 2500],
    "Genere": ["M", "F", "M", "F", "M"],
    "Acquisto": [1, 0, 1, 0, 1]
}
df = pd.DataFrame(data)

X = df[["Età", "Reddito", "Genere"]]
y = df["Acquisto"]

# Trasformazioni numeriche
numeric_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="mean")),  # sostituisce i valori mancanti con la media
    ("scaler", StandardScaler())                  # standardizza i numerici (media 0, varianza 1)
])

# Trasformazioni categoriali
categorical_transformer = Pipeline(steps=[
    ("encoder", OneHotEncoder(handle_unknown="ignore")) # trasforma Genere in variabili binarie
])

# ColumnTransformer per gestire tipi diversi di variabili
preprocessor = ColumnTransformer(
    transformers=[
        ("num", numeric_transformer, ["Età", "Reddito"]),
        ("cat", categorical_transformer, ["Genere"])
    ])

# Pipeline completa (trasformazioni + modello)
clf = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("classifier", LogisticRegression())
])

clf.fit(X, y)
print("Pipeline base addestrata correttamente!")

#Esempio 2 – Creazione di feature numeriche derivate + Scaling
import pandas as pd
from sklearn.preprocessing import MinMaxScaler

# Dataset con altezza e peso
data = {
    "Altezza_cm": [170, 165, 180, 175],
    "Peso_kg": [65, 70, 80, 75]
}
df = pd.DataFrame(data)

# Creazione nuova feature: BMI
df["BMI"] = df["Peso_kg"] / (df["Altezza_cm"]/100) ** 2

# Normalizzazione Min-Max
scaler = MinMaxScaler()
df[["Altezza_cm", "Peso_kg", "BMI"]] = scaler.fit_transform(df[["Altezza_cm", "Peso_kg", "BMI"]])

print(df)

#Esempio 3 – Feature temporali + Interazioni + PCA
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

# Dataset con date e vendite
data = {
    "Data": pd.to_datetime(["2023-01-01", "2023-02-15", "2023-03-20", "2023-04-10"]),
    "Vendite": [100, 150, 200, 250],
    "Promozione": [1, 0, 1, 0]
}
df = pd.DataFrame(data)

# Estrazione di feature temporali
df["Anno"] = df["Data"].dt.year
df["Mese"] = df["Data"].dt.month
df["GiornoSettimana"] = df["Data"].dt.dayofweek
df["Weekend"] = df["GiornoSettimana"].apply(lambda x: 1 if x >= 5 else 0)

# Creazione di interazione
df["Promo*Mese"] = df["Promozione"] * df["Mese"]

# Normalizzazione + PCA
scaler = StandardScaler()
X_scaled = scaler.fit_transform(df[["Vendite", "Mese", "GiornoSettimana", "Promo*Mese"]])

pca = PCA(n_components=2)  # riduzione a 2 componenti principali
X_pca = pca.fit_transform(X_scaled)

print("Varianza spiegata da PCA:", pca.explained_variance_ratio_)
print("Nuove feature PCA:\n", X_pca)