# Esercizio 1
# Genera un dataset di 500 mila righe con colonne id, name, salary e department.
# Carica solo le colonne necessarie, elimina duplicati e valori nulli, applica anonimizzazione 
# su name e imposta id come indice. Misura la memoria e i tempi di ricerca prima e dopo ottimizzazione

import pandas as pd
import numpy as np
import time
import hashlib

# Generazione dataset simulato
n = 500_000
df_base = pd.DataFrame({
    'id': np.arange(1, n + 1),
    'name': np.random.choice(['Anna', 'Luca', 'Marco', 'Giulia', 'Sara', 'Paolo'], size=n),
    'salary': np.random.randint(25_000, 80_000, size=n),
    'department': np.random.choice(['HR', 'IT', 'Finance', 'Marketing'], size=n)
})

print("Info iniziale:")
print(df_base.info(memory_usage='deep'))

# Simulazione caricamento colonne necessarie
df = df_base[['id', 'name', 'salary', 'department']].copy()

# Rimozione duplicati e valori nulli
df.drop_duplicates(inplace=True)
df.dropna(inplace=True)

# Anonimizzazione del nome (hash MD5)
df['name'] = df['name'].apply(lambda x: hashlib.md5(x.encode()).hexdigest())

# Impostazione indice su id
df.set_index('id', inplace=True)

# Misura memoria e tempo di ricerca
memoria_ottimizzata = df.memory_usage(deep=True).sum() / 1024**2

start_time = time.time()
_ = df.loc[np.random.randint(1, n)]
tempo_ricerca = time.time() - start_time

print(f"\n Memoria dopo ottimizzazioni: {memoria_ottimizzata:.2f} MB")
print(f"Tempo medio di ricerca con indice: {tempo_ricerca:.6f} secondi")

# Esercizio 2
# Crea un dataset con 1 milione di righe, includendo colonne numeriche con valori grandi.
# Applica downcasting a int32 e float32 e confronta l'uso della memoria, poi esegui un'aggregazione
# complessa (groupby e sum) e confronta i tempi prima e dopo il downcasting

# Creazione dataset numerico grande
n = 1_000_000
df_numerico = pd.DataFrame({
    'Gruppo': np.random.choice(['A', 'B', 'C', 'D'], size=n),
    'Valore_int': np.random.randint(1_000_000, 100_000_000, size=n),
    'Valore_float': np.random.rand(n) * 10_000
})

# Misura memoria iniziale
memoria_iniziale = df_numerico.memory_usage(deep=True).sum() / 1024**2

# Benchmark aggregazione prima del downcast
start_pre = time.time()
_ = df_numerico.groupby('Gruppo')[['Valore_int', 'Valore_float']].sum()
tempo_pre = time.time() - start_pre

# Downcasting
df_numerico['Valore_int'] = pd.to_numeric(df_numerico['Valore_int'], downcast='integer')
df_numerico['Valore_float'] = pd.to_numeric(df_numerico['Valore_float'], downcast='float')

# Misura memoria finale
memoria_finale = df_numerico.memory_usage(deep=True).sum() / 1024**2

# Benchmark aggregazione dopo downcast
start_post = time.time()
_ = df_numerico.groupby('Gruppo')[['Valore_int', 'Valore_float']].sum()
tempo_post = time.time() - start_post

print(f"\nMemoria iniziale: {memoria_iniziale:.2f} MB")
print(f"Memoria dopo downcast: {memoria_finale:.2f} MB")
print(f"Riduzione memoria: {memoria_iniziale - memoria_finale:.2f} MB")

print(f"\nTempo aggregazione prima: {tempo_pre:.4f} s")
print(f"Tempo aggregazione dopo: {tempo_post:.4f} s")

# Esercizio 3
# Genera un dataset misto con colonne id, name, salary, city e department, con valori ripetuti
# e mancanti casuali. Applica pulizia, anonimizzazione dei nomi, indicizzazione avanzata e 
# conversione di colonne categoriche

# Generazione dataset misto
n = 300_000
df_misto = pd.DataFrame({
    'id': np.arange(1, n + 1),
    'name': np.random.choice(['Luca', 'Anna', 'Paolo', 'Sara', 'Marco'], size=n),
    'salary': np.random.randint(25_000, 80_000, size=n),
    'city': np.random.choice(['Roma', 'Milano', 'Torino', 'Napoli', 'Bologna'], size=n),
    'department': np.random.choice(['IT', 'HR', 'Finance', 'Marketing'], size=n)
})

# Inserimento di duplicati e valori mancanti casuali
df_misto.loc[np.random.choice(df_misto.index, 5000, replace=False), 'city'] = np.nan
df_misto.loc[np.random.choice(df_misto.index, 3000, replace=False), 'salary'] = np.nan
df_misto = pd.concat([df_misto, df_misto.sample(2000, random_state=42)], ignore_index=True)

print("Info iniziale:")
print(df_misto.info(memory_usage='deep'))

# Pulizia: rimozione duplicati e NaN
df_misto.drop_duplicates(inplace=True)
df_misto.dropna(inplace=True)

# Anonimizzazione nome
df_misto['name'] = df_misto['name'].apply(lambda x: hashlib.sha1(x.encode()).hexdigest())

# Conversione colonne categoriche
for col in ['city', 'department']:
    df_misto[col] = df_misto[col].astype('category')

# Indicizzazione avanzata (multi-index con città e reparto)
df_misto.set_index(['city', 'department'], inplace=True)

# Misurazione memoria finale
memoria_finale = df_misto.memory_usage(deep=True).sum() / 1024**2

print("\n Info dopo ottimizzazione:")
print(df_misto.info(memory_usage='deep'))
print(f"\nMemoria finale dopo ottimizzazioni: {memoria_finale:.2f} MB")