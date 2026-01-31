# Esercizio 1 
# Crea un df con due colonne: lunghezza e larghezza. Aggiungi una nuova colonna che calcoli l'area del rettangolo

import pandas as pd

rett = {
    "Altezza": [10,20,30,40],
    "Larghezza": [5,10,15,20]
}

df_rett = pd.DataFrame(rett)

df_rett["Area_Rettangolo"] = (df_rett["Larghezza"]*df_rett["Altezza"])/2
print (df_rett)

# Esercizio 2 
# Genera un df con una colonna categoriale "Tipo" (es. A, B, c) e un colonna numerica "Valore".
# Applica un one hot encoding alla colonna "Tipo"

categorie = {
    "Tipo": ["A", "B", "C", "A", "B", "C"],
    "Valore": [100,200,300,400,500,600]
    }

df_cat = pd.DataFrame(categorie)

df_encoded = pd.get_dummies(df_cat, columns=["Tipo"])
print (df_encoded)

# Esercizio 3
# Crea un df con date giornaliere e valori numerici casuali. Estrai le feature:
# giorno della settimana, mesi e differenza rispetto al giorno prima 

data = {
    "Data": pd.to_datetime(["2023-01-01", "2023-02-15", "2023-03-20"]),
    "Vendite": [100,150,200]
}

df = pd.DataFrame(data)

df["giorno_settimana"] = df["Data"].dt.weekday
df["mese"] = df["Data"].dt.month
df["differenza vendite"] = df["Vendite"].diff()

print (df)
