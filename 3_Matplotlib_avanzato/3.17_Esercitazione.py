# esercizio 1 - layout multipli

import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import numpy as np
import seaborn as sns
import pandas as pd
from mpl_toolkits.mplot3d import Axes3D

# creazione di array di esempio con 100 numeri equidistanti tra 0 e 10
x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.cos(x)
y3 = y1 * y2
dates = pd.date_range("2023-01-01", periods=10)
df = pd.DataFrame({
    "Date": dates,
    "Vendite": [100, 120, 150, 130, 160, 170, 200, 210, 190, 220],
    "Profitto": [20,25,30,28,35,33,40,42,38,45]
})

fig = plt.figure(figsize=(12,6))

# divisione della griglia in una 2x2
gs = gridspec.GridSpec(2,2, figure=fig)

# controllo manuale del layout
ax1 = fig.add_subplot(gs[0,0])  # prima riga, prima colonna
ax2 = fig.add_subplot(gs[0,1])  # prima riga, seconda colonna
ax3 = fig.add_subplot(gs[1,:])  # tutta la seconda riga


ax1.plot(x, y1, label="sin(x)")
ax2.plot(x, y2, label="cos(x)")
ax1.set_title("Funzioni trigonometriche")
ax1.legend()
ax1.grid(True)

sns.boxplot(y=df["Vendite"], ax=ax2)
ax2.set_title("Boxplot vendite")

ax3.plot(df["Date"], df["Vendite"], label="Vendite")
ax3.plot(df["Date"], df["Profitto"], label="Profitto", marker="s")
ax3.legend()
ax3.grid(True)

# sistemazione in automatico della griglia
plt.tight_layout()
plt.show()

# Esercizio 2

# creazione di array di esempio con 100 valori logaritmici equidistanti tra 10^0.1 e 10^2
x = np.logspace(0.1, 2, 100)
y = x**2 *np.random.rand(100)

plt.figure(figsize=(8,5))
plt.plot(x, y, marker="o")
plt.xscale("log")
plt.yscale("log")
plt.xticks([0.1, 1, 10, 100], ["0.1", "1", "10", "100"])
plt.yticks([0.1, 1, 10, 100, 1000, 10000], ["0.1", "1", "10", "100", "1000", "10000"])
plt.grid(True, which="both", linestyle="--", alpha=0.5)

# creazione annotazione dinamica per trovare il valore massimo di y
max_idx = np.argmax(y)
plt.annotate(f"Max={y[max_idx]:.0f}", xy=(x[max_idx], y[max_idx]),
             xytext=(x[max_idx]+1, y[max_idx]*2),
             arrowprops=dict(facecolor="black"))

plt.title("Grafico logaritmico con annotazione dinamica")
plt.show()

# Esercizio 3

matrix = np.random.rand(5,5)
plt.figure(figsize=(6,5))

# con annot = true mostro i numeri, con cmap scelgo la palette e centro il colore neutro a 0.5
sns.heatmap(matrix, annot=True, cmap="coolwarm", center=0.5)
plt.title("Heatmap con colormap avanzata")
plt.show()

X = np.linspace(-5, 5, 50)
Y = np.linspace(-5, 5, 50)
X, Y = np.meshgrid(X, Y)
Z = np.sin(np.sqrt(X**2+Y**2))
fig = plt.figure(figsize=(7,6))

# creazione di un asse 3D
ax = fig.add_subplot(111, projection="3d")
surf = ax.plot_surface(X, Y, Z, cmap="viridis")
fig.colorbar(surf)
plt.title("Superficie 3D")
plt.show()