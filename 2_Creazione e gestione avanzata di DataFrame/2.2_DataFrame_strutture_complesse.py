#Esempio 1

import numpy as np

# Creazione array multidimensionale
vendite = np.array([[100, 200, 150, 300],
                    [50, 80, 120, 60],
                    [90, 150, 200, 100]])
print("Vendite iniziali:\n", vendite)

# Totale vendite per prodotto - axis = 0 somma per righe
totale_per_prodotto = np.sum(vendite, axis=0)
print("Totale vendite per prodotto:", totale_per_prodotto)

# Media vendite per negozio - axis = 1 calcola per colonna
media_per_negozio = np.mean(vendite, axis=1)
print("Media vendite per negozio:", media_per_negozio)

# Applicazione sconti differenti
sconti = np.array([0.9, 0.8, 0.95, 0.85])
vendite_scontate = vendite * sconti
print("Vendite scontate:\n", vendite_scontate)

#Esempio 2

utenti = {
    "user1": {"nome": "Anna", "contatti": {"email": "anna@mail.com"}, "acquisti": [100, 200, 50]},
    "user2": {"nome": "Luca", "contatti": {"email": "luca@mail.com"}, "acquisti": [20, 80]},
    "user3": {"nome": "Paolo", "contatti": {"email": "paolo@mail.com"}, "acquisti": [150, 120, 30]}
}

print("Utenti iniziali:\n", utenti)

# Calcolo totale acquisti e numero ordini
for user, info in utenti.items():
    totale = sum(info["acquisti"])
    num_ordini = len(info["acquisti"])
    print(f"{user} - Totale acquisti: {totale}, Numero ordini: {num_ordini}")

#Esempio 3

import pandas as pd
import json

# JSON simulato da API
json_data = '''
[
 {"negozio": "N1", "prodotti": [{"nome": "P1", "vendite": [10, 15]}, {"nome": "P2", "vendite": [5, 7]}]},
 {"negozio": "N2", "prodotti": [{"nome": "P1", "vendite": [20]}, {"nome": "P2", "vendite": [10, 5]}]}
]
'''

# Conversione stringa JSON in oggetto Python
data = json.loads(json_data)
print("Dati JSON:\n", data)

# Normalizzazione in DataFrame
records = []
for negozio in data:
    for prodotto in negozio["prodotti"]:
        for vendita in prodotto["vendite"]:
            records.append({"negozio": negozio["negozio"], "prodotto": prodotto["nome"], "vendite": vendita})

df = pd.DataFrame(records)
print("DataFrame normalizzato:\n", df)

# Aggregazione vendite per negozio e prodotto - reset index trasforma l'indice multilivello in indice bidimensionale
totali = df.groupby(["negozio", "prodotto"])["vendite"].sum().reset_index()
print("Totale vendite per negozio e prodotto:\n", totali)