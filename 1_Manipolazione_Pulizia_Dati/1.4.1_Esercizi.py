# Esercizio 1
# Creare un DataFrame con almeno 10 valori numeri e individuare gli outlier con la deviazione standard (soglia 2).

import pandas as pd

valori = {"Valori": [1,2,3,4,500,400,5,6,7,8]}
df_valori = pd.DataFrame(valori)

media = df_valori["Valori"].mean()
dev_std = df_valori["Valori"].std()
df_valori["Outlier"] = (abs(df_valori["Valori"] - media) > 2*dev_std)
print (df_valori)

# Esercizio 2
# Applicare il metodo IQR su un dataset di 20 valori e rimuovere le righe con gli outlier.
# Mostra il dataset pulito

import numpy as np

db = {"Valori": [1,2,3,4,500,400,5,6,7,8,9,10,11,12,13,14,15,16,1000,50000]}
df_2 = pd.DataFrame(db)

Q1 = df_2["Valori"].quantile(0.25)
Q3 = df_2["Valori"].quantile(0.75)
IQR = Q3- Q1

limite_basso = Q1 - 1.5*IQR
limite_alto = Q3 +1.5*IQR
df_2["Outlier"] = (df_2["Valori"] < limite_basso) | (df_2["Valori"] > limite_alto)

# questa righa di codice rimuove gli outlier
df_new = df_2[df_2["Outlier"]==False]
    
print (df_new)

# Esercizio 3
# Utilizzare l'Isolation Forest su un dataset con due colonne numeriche (es altezza e peso).
# Individua gli outlier e visualizza i risultati in un DataFrame con una colonna aggiuntiva che 
# indichi i valori anomali. 

data = {
    "Peso": [50,50,60,60,70,70,120],
    "Altezza": [150,155,200,170,150,160,165]
}

df = pd.DataFrame(data)

from sklearn.ensemble import IsolationForest

model = IsolationForest(contamination=0.2, random_state=42)
df["Outlier"] = model.fit_predict(df)
# in questo caso il risultato darà -1 per outlier e 1 per valori in regola, 
# quindi vanno convertiti i risultati per maggiore chiarezza

df["Outlier"] = df["Outlier"].replace({-1: "Outlier", 1: "Normale"})

print("\n Risultati con individuazione outlier:")
print(df)



