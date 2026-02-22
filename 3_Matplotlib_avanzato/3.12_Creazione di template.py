# Esempio 1 - applicare uno stile di tipo mplstyle

import matplotlib.pyplot as plt
import numpy as np

plt.style.use("azienda.mplstyle")

x = np.arange(10)
y = np.random.randint(5, 15, size=10)

plt.plot(x, y, label="vendite")
plt.title("Grafico vendite - stile aziendale")
plt.xlabel("Giorni")
plt.ylabel("Unità vendute")
plt.legend()
plt.show()

# Esermpio 2 - creazione palette colori

palette = {"primario": "#1f77b4", "secondario": "#ff7f0e"}

x = np.arange(12)
vendite = np.random.randint(50, 150, size=12)
acquisti = np.random.randint(30, 100, size=12)

plt.plot(x, vendite, color=palette["primario"])
plt.plot(x, acquisti, color=palette["secondario"])
plt.title("Vendite vs acquisti")
plt.xlabel("Mese")
plt.ylabel("Unità")
plt.legend()
plt.show()

# Esercizio 3 - impostazione di font

plt.rcParams["font.Family"] = "Arial"
x = np.linspace(0, 10, 100)
y = np.sin(x)

plt.plot(x, y, label="Trend")
plt.title("Trend settimanale - Brand XYZ", fontsize=14, fontweight="bold")
plt.xlabel("Giorni")
plt.ylabel("Valore")
plt.legend()
plt.show()

#Esempio 4
import matplotlib.pyplot as plt
import pandas as pd

# Dati sintetici
df = pd.DataFrame({
    "Prodotto": ["A", "B", "C", "D"],
    "Vendite": [120, 150, 90, 60]
})

fig, ax = plt.subplots(figsize=(6,4))
ax.axis("tight")
ax.axis("off")

# Creo tabella
table = ax.table(cellText=df.values, colLabels=df.columns, loc="center", cellLoc="center")
table.auto_set_font_size(False)
table.set_fontsize(12)
table.scale(1, 2)

plt.title("Tabella vendite - Report aziendale", fontsize=14)
plt.show()