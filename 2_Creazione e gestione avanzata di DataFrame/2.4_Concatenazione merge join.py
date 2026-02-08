#Esempio 1 

import pandas as pd
import numpy as np

# Array NumPy con vendite giornaliere
giornaliere = np.array([[1, 100], [2, 150]])
settimanali = np.array([[3, 200], [4, 250]])

# Trasformiamo in DataFrame
df_giornaliere = pd.DataFrame(giornaliere, columns=["Giorno","Vendite"])
df_settimanali = pd.DataFrame(settimanali, columns=["Giorno","Vendite"])

# Concatenazione verticale
df_totale = pd.concat([df_giornaliere, df_settimanali], axis=0, ignore_index=True)

print("Vendite combinate:\n", df_totale)

#Esempio 2 

# Dizionario annidato con transazioni
data = [
    {"cliente":1, "transazioni":[{"prodotto":"P1","importo":100},{"prodotto":"P2","importo":50}]},
    {"cliente":2, "transazioni":[{"prodotto":"P3","importo":200}]}
]

# Normalizzazione in DataFrame
records = []
for item in data:
    for t in item["transazioni"]:
        records.append({"cliente": item["cliente"], "prodotto": t["prodotto"], "importo": t["importo"]})

df_transazioni = pd.DataFrame(records)

# DataFrame clienti
df_clienti = pd.DataFrame({"cliente":[1,2,3], "nome":["Anna","Luca","Paolo"]})

# Merge left per mantenere tutti i clienti
df_merge = pd.merge(df_clienti, df_transazioni, on="cliente", how="left")

print("Merge con dizionari annidati:\n", df_merge)

#Esempio 3 

import json

# JSON simulato API
json_data = '''
[
 {"cliente":1,"negozio":"S1","promo":10},
 {"cliente":2,"negozio":"S2","promo":15}
]
'''
promozioni = pd.json_normalize(json.loads(json_data))

# DataFrame vendite
vendite = pd.DataFrame({"cliente":[1,2,3], "negozio":["S1","S2","S3"], "vendite":[100,200,150]})

# Merge su due chiavi
df_final = pd.merge(vendite, promozioni, on=["cliente","negozio"], how="left")

#Esempio 4

# DataFrame clienti
df_clienti = pd.DataFrame({"cliente":[1,2,3], "nome":["Anna","Luca","Paolo"]})

# Transazioni
df_trans = pd.DataFrame({"cliente":[1,2,2], "importo":[100,150,200]})

# Promozioni
df_promo = pd.DataFrame({"cliente":[1,3], "sconto":[10,15]})

# Bonus
df_bonus = pd.DataFrame({"cliente":[2,3], "bonus":[5,7]})

# Merge multiplo con outer join
merge1 = pd.merge(df_clienti, df_trans, on="cliente", how="outer")
merge2 = pd.merge(merge1, df_promo, on="cliente", how="outer")
df_final = pd.merge(merge2, df_bonus, on="cliente", how="outer")

print("Join complesso multiplo:\n", df_final)