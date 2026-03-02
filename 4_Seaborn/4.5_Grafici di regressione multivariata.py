import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

df = pd.DataFrame({
    "ore_studio": [5, 10, 15, 8, 12, 7, 14, 9, 11, 16],
    "voto": [22, 26, 30, 24, 28, 23, 29, 25, 27, 30],
    "corso": ["Informatica", "Economia", "Ingegneria", "Informatica", "Economia", "Ingegneria", "Informatica", "Economia", "Ingegneria", "Informatica"],
    "genere": ["M", "F", "M", "F", "M", "F", "M", "F", "M", "F"],
    "anno": [1, 1, 2, 2, 3, 3, 1, 2, 3, 1]
})

# Esempio 1 - regressione lineare semplice
# con ci=95 definiamo l'intervallo di confidenza
# con scatter_kws={"s":40, "alpha":0.6} andiamo a definire dimensione dei punti e trasparenza
sns.lmplot(data=df, x="ore_studio", y="voto", height=5, aspect=1.2, ci=95, scatter_kws={"s":40, "alpha":0.6} )
plt.title("Relazione lineare tra ore di studio e voto")
plt.xlabel("Ore di studio settimanale")
plt.ylabel("Voto")
plt.show()

# Esempio 2 -  regressione lineare multivariata
sns.lmplot(data=df, x="ore_studio", y="voto", hue="corso", height=5, aspect=1.3, ci=None)
plt.title("Regressione per corso di laurea")
plt.xlabel("Ore di studio settimanale")
plt.ylabel("Voto medio")
plt.show()

# Esempio 3 - aggiunta dimensione extra con col e row
sns.lmplot(data=df, x="ore_studio", y="voto", hue="corso", col="genere", row="anno", height=4)
plt.suptitle("Regressione multiple per genere e anno")
plt.show()