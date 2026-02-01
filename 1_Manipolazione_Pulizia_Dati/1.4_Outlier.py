# Esempio 1 - con dev std

import pandas as pd

data = {"Valori": [10,12,11,13,12,100]}
df = pd.DataFrame(data)

media = df["Valori"].mean()
dev_std = df["Valori"].std()

# abs ci ritorna il valore assoluto. 
# In questo caso printiamo i valori che sono maggiori del doppio della dev std con una colonna di booleani, 
# così possiamo capire quali sono gli outlier a colpo d'occhio 

df["Outlier"] = (abs(df["Valori"] - media) > 2*dev_std)
print (df)

# Esempio 2 - IQR

data = {"Valori": [5,7,8,5,6,100,120]}
df = pd.DataFrame(data)

# calcolo dei quantili
Q1 = df["Valori"].quantile(0.25)
Q3 = df["Valori"].quantile(0.75)

# calcolo IQR
IQR = Q3- Q1

limite_basso = Q1 - 1.5*IQR
limite_alto = Q3 +1.5*IQR

df["Outlier"] = (df["Valori"] < limite_basso) | (df["Valori"] > limite_alto)
print (df)

# in questo caso il print ritorna tutto falso, perché sia 100 che 120 sono entrambi
# all'interno del limite alto e basso della distribuzione, mentre con la dev std no

# Esempio 3 - rilevamento con Isolation Forest

from sklearn.ensemble import IsolationForest

data = {"Valori": [5,6,7,5,6,100,120]}
df = pd.DataFrame(data)

# 0.2 vuol dire che prevediamo il 20% di contaminazione outlier nel dataset
model = IsolationForest(contamination=0.2, random_state=42)
df["Outlier"] = model.fit_predict(df["Valori"])
print (df)