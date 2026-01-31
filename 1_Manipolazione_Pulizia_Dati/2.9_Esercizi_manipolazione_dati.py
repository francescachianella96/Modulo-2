import pandas as pd
import numpy as np

# Esercizio 1 - pulizia e validazione dati del datase

data = {"Nome":["anna", "LUCA", None, "Paolo", "Marta"],
        "Email": ["anna@mail.com", "LUCA@", None, "paolo@mail.com", "marta@test"],
        "Età": [25, None,30,28,None],
        "Paese":["IT","IT","FR","IT","ES"]
        }

df = pd.DataFrame(data)

# pulizia colonna nome
df["Nome"] = df["Nome"].map(lambda x: x.strip().capitalize() if pd.notnull(x) else x)
# validazione mail
df["Email"] = df["Email"].map(lambda x: x.strip().lower() if pd.notnull(x) else x)
df["Email_valida"] = df["Email"].str.contains(r"^\w+[\.-]?\w+@\w+\.\w+$", na = False)
# gestione dati mancanti
df["Età"] = df["Età"].fillna(df["Età"].median())
df["Paese"] = df["Paese"].astype("category")
summary = df.isna().sum().to_dict()

print (df)

# Esercizio 2 - aggregazione vendite multistore su base settimanale

data = {"Store":["S1", "S2", "S1", "S3", "S2"],
        "Prodotto": ["P1", "P2", "P1", "P3", "P2"],
        "Data": ["2023-01-01", "2023-01-02", "2023-01-08", "2023-02-01", "2023-02-10"],
        "Vendite": [100,200,150,300,250]}

df = pd.DataFrame(data)

df["Store"] = df["Store"].astype("category")
df["Prodotto"] = df["Prodotto"].astype("category")
df["Data"] = pd.to_datetime(df["Data"])
df = df.set_index("Data")
settimanale = df.groupby(["Store", "Prodotto"]).resample("W")["Vendite"].sum()
mensile = df.groupby(["Store", "Prodotto"]).resample("ME")["Vendite"].sum()
Q1 = mensile.quantile(0.25)
Q3 = mensile.quantile(0.75)
IQR = Q3 - Q1
outliers = mensile [(mensile < Q1 - 1.5*IQR) | (mensile > Q3 +1.5*IQR)]
df["Vendite"] = pd.to_numeric(df["Vendite"], downcast="integer")

print (df)

# Esercizio 3 - dataset con feature

data = {
    "timestamp": [
        "2023-03-01T12:00:00Z",
        "2023-03-01T12:01:30Z",
        "2023-03-01T13:05:00Z"
    ],
    "user_id": [1, 2, 1],
    "amount": [10.0, 5.0, 7.5]
}

df = pd.DataFrame(data)

# parsing timestamp (timezone-aware)
df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)

# conversione a timezone locale + arrotondamento al minuto
df["timestamp_local"] = (
    df["timestamp"]
    .dt.tz_convert("Europe/Rome")
    .dt.round("min")
)

# ordinamento e indice temporale
df = df.sort_values("timestamp_local").set_index("timestamp_local")

# resampling al minuto
series = (
    df.resample("min")
      .agg(
          amount=("amount", "sum"),
          user_id=("user_id", "count")
      )
      .fillna(0)
)

# rolling temporale (CORRETTO in pandas 3.0)
series["sum_24h"] = series["amount"].rolling("24h", min_periods=1).sum()
series["avg_7d"] = series["amount"].rolling("7d", min_periods=1).mean()

print(series)

# Esercizio 1
# Pulizia stringhe e email, validazione pattern email, conversione date in datetime e calcolo età reale, imputazione valori mancanti con media/mediana, identificazione outlier numerici, trasformazione colonne ripetute in tipo categorico.

import re
from datetime import datetime

# Caricamento dataset di esempio
df_clienti = pd.DataFrame({
    'Nome': ['Mario Rossi', 'Luigi Bianchi', None, 'Anna Verdi', 'Paolo Neri'],
    'Email': ['mario.rossi@gmail.com', 'luigi@@bianchi.it', 'anna.verdi@dominio.com', None, 'paolo.neri@gmail.com'],
    'Data_nascita': ['1985-05-15', '1990-12-01', '1988-07-20', '2000-03-05', None],
    'Età': [38, 33, 35, 23, np.nan],
    'Stipendio': [2500, 3200, 2800, None, 3000],
    'Città': ['Roma', 'Milano', 'Roma', 'Torino', 'Milano']
})

# Pulizia stringhe
df_clienti['Nome'] = df_clienti['Nome'].str.strip().str.title()
df_clienti['Città'] = df_clienti['Città'].str.strip().str.title()

# Validazione pattern email
email_pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
df_clienti['Email_valida'] = df_clienti['Email'].apply(lambda x: bool(re.match(email_pattern, x)) if pd.notnull(x) else False)

# Conversione Data_nascita in datetime e calcolo età reale
df_clienti['Data_nascita'] = pd.to_datetime(df_clienti['Data_nascita'], errors='coerce')
oggi = pd.Timestamp.today()
df_clienti['Età_reale'] = df_clienti['Data_nascita'].apply(lambda x: oggi.year - x.year - ((oggi.month, oggi.day) < (x.month, x.day)) if pd.notnull(x) else np.nan)

# Imputazione valori mancanti
df_clienti['Età'].fillna(df_clienti['Età'].median(), inplace=True)
df_clienti['Stipendio'].fillna(df_clienti['Stipendio'].mean(), inplace=True)

# Identificazione outlier (Z-score)
numeric_cols = ['Età', 'Stipendio']
for col in numeric_cols:
    mean, std = df_clienti[col].mean(), df_clienti[col].std()
    df_clienti[col + '_outlier'] = df_clienti[col].apply(lambda x: abs(x - mean)/std > 3)

# Trasformazione colonne ripetute in tipo categorico
df_clienti['Città'] = df_clienti['Città'].astype('category')

print(df_clienti)

# Esercizio 2
# Pulizia stringhe e uniformazione categorie, conversione date, calcolo giorni dalla prima vendita, rilevamento outlier su prezzo e quantità, creazione feature (ricavo totale, log del prezzo, interazioni quantità-mese), ottimizzazione memoria.

import pandas as pd
import numpy as np

# Caricamento dataset di esempio
df_vendite = pd.DataFrame({
    'Prodotto': ['Pane', 'Pizza', 'Pane', 'Bibita', 'Pizza'],
    'Categoria': ['Alimentari', 'alimentari', 'Alimentari', 'Bevande', 'Alimentari'],
    'Prezzo': [1.5, 8.0, 1.5, 2.0, 8.0],
    'Quantità': [10, 5, 12, 20, 4],
    'Data_vendita': ['2025-01-01', '2025-01-02', '2025-01-03', '2025-01-02', '2025-01-05']
})

# Pulizia stringhe e uniformazione categorie
df_vendite['Prodotto'] = df_vendite['Prodotto'].str.strip().str.title()
df_vendite['Categoria'] = df_vendite['Categoria'].str.strip().str.title()

# Conversione data e calcolo giorni dalla prima vendita
df_vendite['Data_vendita'] = pd.to_datetime(df_vendite['Data_vendita'])
prima_vendita = df_vendite['Data_vendita'].min()
df_vendite['Giorni_dalla_prima'] = (df_vendite['Data_vendita'] - prima_vendita).dt.days

# Rilevamento outlier (Z-score)
for col in ['Prezzo', 'Quantità']:
    mean, std = df_vendite[col].mean(), df_vendite[col].std()
    df_vendite[col + '_outlier'] = df_vendite[col].apply(lambda x: abs(x - mean)/std > 3)

# Creazione feature
df_vendite['Ricavo_totale'] = df_vendite['Prezzo'] * df_vendite['Quantità']
df_vendite['Log_prezzo'] = np.log1p(df_vendite['Prezzo'])
df_vendite['Interazione_qta_mese'] = df_vendite['Quantità'] * df_vendite['Data_vendita'].dt.month

# Ottimizzazione memoria
df_vendite['Prodotto'] = df_vendite['Prodotto'].astype('category')
df_vendite['Categoria'] = df_vendite['Categoria'].astype('category')
df_vendite['Quantità'] = df_vendite['Quantità'].astype('int16')
df_vendite['Prezzo'] = df_vendite['Prezzo'].astype('float32')

print(df_vendite.info())
print(df_vendite)

# Esercizio 3
# Pipeline completa su dataset mixato, pulizia stringhe, validazione email, gestione valori mancanti, outlier, feature engineering numerica e categoriale, estrazione dati temporali, differenze tra date, uso di apply/map/lambda per creare almeno 2 nuove colonne derivate, analisi memoria.

import pandas as pd
import numpy as np
import re

# Caricamento dataset di esempio
df_mix = pd.DataFrame({
    'Nome': ['Mario Rossi', 'Luigi Bianchi', 'Anna Verdi'],
    'Email': ['mario.rossi@gmail.com', 'luigi@@bianchi.it', 'anna.verdi@dominio.com'],
    'Data_iscrizione': ['2023-01-01', '2023-02-15', '2023-03-10'],
    'Età': [38, 33, 23],
    'Stipendio': [2500, 3200, 2800],
    'Città': ['Roma', 'Milano', 'Torino'],
    'Prodotto': ['Pane', 'Pizza', 'Bibita'],
    'Categoria': ['Alimentari', 'Alimentari', 'Bevande'],
    'Vendite': [10, 5, 20],
    'Giorni_attivi': [100, 80, 50]
})

# Pulizia stringhe
df_mix['Nome'] = df_mix['Nome'].str.strip().str.title()
df_mix['Città'] = df_mix['Città'].str.strip().str.title()
df_mix['Prodotto'] = df_mix['Prodotto'].str.strip().str.title()
df_mix['Categoria'] = df_mix['Categoria'].str.strip().str.title()

# Validazione email
email_pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
df_mix['Email_valida'] = df_mix['Email'].apply(lambda x: bool(re.match(email_pattern, x)) if pd.notnull(x) else False)

# Conversione date e calcolo differenze
df_mix['Data_iscrizione'] = pd.to_datetime(df_mix['Data_iscrizione'])
oggi = pd.Timestamp.today()
df_mix['Giorni_dalla_iscrizione'] = (oggi - df_mix['Data_iscrizione']).dt.days

# Gestione valori mancanti (se presenti)
for col in ['Età', 'Stipendio', 'Vendite', 'Giorni_attivi']:
    df_mix[col].fillna(df_mix[col].median(), inplace=True)

# Identificazione outlier (Z-score)
numeric_cols = ['Età', 'Stipendio', 'Vendite', 'Giorni_attivi']
for col in numeric_cols:
    mean, std = df_mix[col].mean(), df_mix[col].std()
    df_mix[col + '_outlier'] = df_mix[col].apply(lambda x: abs(x - mean)/std > 3)

# Feature engineering
df_mix['Ricavo_totale'] = df_mix['Vendite'] * df_mix['Stipendio']/100  # esempio proporzionale
df_mix['Log_Stipendio'] = np.log1p(df_mix['Stipendio'])
df_mix['Prodotto_x_Vendite'] = df_mix.apply(lambda row: f"{row['Prodotto']}_{row['Vendite']}", axis=1)
df_mix['Età_per_Giorni'] = df_mix.apply(lambda row: row['Età'] * row['Giorni_attivi'], axis=1)

# Ottimizzazione memoria
categorical_cols = ['Nome', 'Città', 'Prodotto', 'Categoria']
for col in categorical_cols:
    df_mix[col] = df_mix[col].astype('category')
numeric_cols_small = ['Età', 'Stipendio', 'Vendite', 'Giorni_attivi']
for col in numeric_cols_small:
    df_mix[col] = df_mix[col].astype('int16')

# Analisi memoria
mem_before = df_mix.memory_usage(deep=True).sum()
print(f"Memoria ottimizzata (byte): {mem_before}")

print(df_mix)