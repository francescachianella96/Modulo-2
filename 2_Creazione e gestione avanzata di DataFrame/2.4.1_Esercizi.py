# Esercizio 1
# Concatenare due array Numpy di vendite giornaliere e trasformarli in DataFrame, reset indice

import numpy as np
import pandas as pd

# vendite di due settimane
vendite_sett1 = np.array([100, 120, 90, 110, 130])
vendite_sett2 = np.array([140, 150, 160, 155, 145])

# concatenazione
vendite_tot = np.concatenate([vendite_sett1, vendite_sett2])

df_vendite = pd.DataFrame(vendite_tot, columns=["vendite"])

# reset indice
df_vendite.reset_index(drop=True, inplace=True)

print(df_vendite)


# Esercizio 2
# Normalizzare un dizionario annidato di transazioni per cliente e fare merge con dati anagrafici

# dizionario annidato
transazioni = {
    "C001": [
        {"id_trans": 1, "importo": 100},
        {"id_trans": 2, "importo": 150}
    ],
    "C002": [
        {"id_trans": 3, "importo": 200}
    ]
}
righe = []
for cliente, lista_trans in transazioni.items():
    for t in lista_trans:
        t["id_cliente"] = cliente
        righe.append(t)

df_trans = pd.DataFrame(righe)

# dati anagrafici
df_clienti = pd.DataFrame({
    "id_cliente": ["C001", "C002"],
    "nome": ["Mario", "Luca"]
})

# merge
df_merge = df_trans.merge(df_clienti, on="id_cliente", how="left")

print(df_merge)

# Esercizio 3
# Caricare JSON di promozioni da API e far emerge con vendite multiple, usando due chiavi 
# e suffissi per colonne duplicate

# simuliamo risposta API
json_promozioni = [
    {"id_prodotto": 1, "data": "2024-01-01", "sconto": 10},
    {"id_prodotto": 2, "data": "2024-01-01", "sconto": 20}
]

df_promo = pd.DataFrame(json_promozioni)

# vendite
df_vendite = pd.DataFrame({
    "id_prodotto": [1, 2],
    "data": ["2024-01-01", "2024-01-01"],
    "prezzo": [100, 200]
})

# merge su due chiavi
df_merge = df_vendite.merge(
    df_promo,
    on=["id_prodotto", "data"],
    how="left",
    suffixes=("_vendita", "_promo")
)

print(df_merge)


# Esercizio 4
# Integrare clienti, transazioni, promozioni e bonus in join multiplo con outler join, gestendo Nan,
# colonne duplicati e dati mancanti

# bonus clienti
df_bonus = pd.DataFrame({
    "id_cliente": ["C001"],
    "bonus": [50]
})

# join multiplo
df_finale = (
    df_merge
    .merge(df_trans, on="id_prodotto", how="outer")
    .merge(df_clienti, on="id_cliente", how="outer")
    .merge(df_bonus, on="id_cliente", how="outer")
)

# gestione NaN
df_finale.fillna({
    "sconto": 0,
    "bonus": 0
}, inplace=True)

print(df_finale)
