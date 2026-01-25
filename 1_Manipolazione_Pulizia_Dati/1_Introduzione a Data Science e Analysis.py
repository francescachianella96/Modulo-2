import pandas as pd
import matplotlib.pyplot as plt

# Creazione dataset esempio

dati = {"Settimana":[1,2,3,4,5,6],
        "Vendite": [250,300,400,350,450,500]}

df = pd.DataFrame(dati)

media_vendite = df["Vendite"].mean()
print("Media vendite:", media_vendite)

# Creazione grafico a barre per visualizzazione più semplice

#Esercizio - Aggiungi un grafico a linee sopra quello a barre per visualizzare meglio il trend
#Aggiunto qui altrimenti si creano due grafici

plt.bar(df["Settimana"], df["Vendite"], color="skyblue")
plt.plot(df["Vendite"], marker="o")
plt.axhline(media_vendite, color="red", linestyle="--", label="Media")
plt.xlabel("Settimana")
plt.ylabel("Vendite")
plt.title("Vendite settimanali")
plt.legend()
plt.show()

# Esercizio
# Qual è la settimana con le vendite massime?

max_vendite = df.loc[df["Vendite"].idxmax(), "Settimana"]

# non dà errore ma suggerimento, poi funziona lo stesso perché gli sto effettivamente passando un indice

print("La settimana con le vendite più alte è:", max_vendite)

# Cambia i colori delle barre in base a una soglia:
# rosso se sotto la media, verde se sopra

colors = ["green" if v > media_vendite else "red" for v in df["Vendite"]]

plt.bar(df["Settimana"], df["Vendite"], color=colors)
plt.show()