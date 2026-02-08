# Esercizio 1
# Crea un array di numpy 5x4 con vendite di 5 negozi per 4 prodotti
# Calcola somma totale e media per ogni riga e colonna, 
# poi applica uno sconto progressivo
# diverso per ciascun prodotto e stampa i risultati

import numpy as np

# Creazione array multidimensionale
vendite = np.array([[100, 200, 150, 300],
                    [50, 80, 120, 60],
                    [90, 150, 200, 100],
                    [70, 120, 180, 130],
                    [60, 200, 300, 80],])

print (vendite)
print("Vendite iniziali:\n", vendite)

# Totale vendite per prodotto 
vendite_prodotto = np.sum(vendite, axis=0)
print("Totale vendite per prodotto:", vendite_prodotto)

# Media vendite per negozio - axis = 1 calcola per colonna
media_negozio = np.mean(vendite, axis=1)
print("Media vendite per negozio:", media_negozio)

# Applicazione sconti differenti
sconti = np.array([0.9, 0.8, 0.95, 0.85])
vendite_scontate = vendite * sconti
print("Vendite scontate:\n", vendite_scontate)

# Esercizio 2
# Crea un dizionario annidato con 4 utenti, ognuno con contatti, 
# lista di acquisti e lista di categorie prodotti acquistati. 
# Calcola totale acquisti, numero ordini e numero categorie distinte 
# acquistate per utente e stampa i risultati

utenti = {
    "user1": {"nome": "Anna", "acquisti": [100, 200, 50], "prodotti": ["tablet", "PC", "console"]},
    "user2": {"nome": "Luca", "acquisti": [20, 80, 130], "prodotti": ["cuffie", "mouse", "tastiera"]},
    "user3": {"nome": "Paolo", "acquisti": [150, 120, 30], "prodotti": ["telefono", "forno", "frigo"]}
}

print("Utenti iniziali:\n", utenti)

# Calcolo totale acquisti e numero ordini. user = v e info = k
for user, info in utenti.items():
    totale = sum(info["acquisti"])
    num_ordini = len(info["acquisti"])
    num_categorie = len(info["prodotti"])
    print(f"{user} - Totale acquisti: {totale}, Numero ordini: {num_ordini}, Numero categorie: {num_categorie}")

# Esercizio 3
# Simula dati JSON annidati per 3 negozi, ciascuno con 3 prodotti e vednite settimanali.
# Normalizza i dati in DataFrame, calcola totale vendite per negozio e prodotto e media settimanale di vendite per prodotto
# Stampa entrambi i DataFrame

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

# Totale vendite per negozio e prodotto
totali = df.groupby(["negozio", "prodotto"])["vendite"].sum().reset_index()
print("Totale vendite per negozio e prodotto:\n", totali)

# Media vendite settimanale per prodotto
totali = df.groupby("prodotto")["vendite"].mean().reset_index()
print("Totale vendite per negozio e prodotto:\n", totali)




