import pandas as pd
import numpy as np

df = pd.DataFrame({
    "a":[1,2,3,4],
    "b":[10,20,30,40]
})

# somma colonne
df["c"] = df ["a"] + df ["b"]

#scalare colonne
df["d"] = df["a"]*2

#funzioni numpy
df["e"] = np.log(df["b"])

#somma cumulata
df["cum_sum"] = df["a"].cumsum

#media per gruppo
df.groupby("g")["b"].mean()

#valore max
df["h"] = (df["a"] + df ["b"]) / df ["b"].max()

df.eval("z= a*b+c", inplace=True)
df.query("a>2 and b <35")

# Esempio 1: manipolazione dei dati

# 1. creazione dizionario
data = {"Prezzo" : [100,200,300,400,500]}

#2. creazione dataframe
df = pd.DataFrame(data)

#3. creazione nuova colonna con operazioni vettoriali - sconto 20%

df["Prezzo_Scontato"] = df["Prezzo"] * 0.8

# Esempio 2: classificare i prezzi in base ad una soglia

df["Categoria"] = ["Alto" if x > 250 else "Basso" for x in df["Prezzo"]]

# Esempio 3: funzione ottimizzata con numpy

df["Categoria"] = np.where(df["Prezzo"]>250, "Alto", "Basso")

#con numpy abbiamo fatto la stessa funzione di prima, solo che così è molto più efficiente

# Esempio 4: abbiamo p e q unitario, vogliamo calcolare prezzo totale

data = {
    "Prodotto" : ["A", "B", "C", "D"],
    "Quantita" : [10,5,3,8],
    "Prezzo_unitario" : [20,50,15,30]
    }

df = pd.DataFrame(data)

df ["Totale"] = df["Quantità"] * df["Prezzo_unitario"]