import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import numpy as np
import seaborn as sns
import pandas as pd

# Esercizio 1
# Genera una serie x = np.linspace(0, 10, 100) e le funzioni y1 = sin(x), y2 = cos(x), y3 = sin(x)*cos(x).
# Crea un layout 2x2 dove:
# Subplot 1 (top-left): grafico a linee di y1 e y2 con legenda e griglia.
# Subplot 2 (top-right): boxplot di y3.
# Subplot 3 (bottom, tutta la larghezza): grafico combinato delle tre serie con annotazioni per i massimi.
# Applica tight_layout() e aggiungi titoli chiari a ogni subplot.

x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.cos(x)
y3 = y1 * y2

fig = plt.figure(figsize=(15,8))

# creazione della griglia 2x2
gs = gridspec.GridSpec(2,2, figure=fig)
ax1 = fig.add_subplot(gs[0,0])  # prima riga, prima colonna
ax2 = fig.add_subplot(gs[0,1])  # prima riga, seconda colonna
ax3 = fig.add_subplot(gs[1,:])  # tutta la seconda riga

ax1.plot(x, y1, label="sin(x)")
ax1.plot(x, y2, label="cos(x)")
ax1.set_title("Funzioni trigonometriche")
ax1.legend()
ax1.grid(True)

sns.boxplot(y3, ax=ax2)
ax2.set_title("Moltiplicazione di sin(x) per cos(x)")

ax3.plot(x, y1, label="sin(x)")
ax3.plot(x, y2, label="cos(x)")
ax3.plot(x, y3, label="sin(x)*cos(x)")
ax3.set_title("Funzioni trigonometriche combinate")
ax3.legend()
ax3.grid(True)

plt.tight_layout()
plt.show()

# Esercizio 2

# Genera un array x = np.logspace(0.1, 2, 100) e y = x**2 * random_noise.
# Crea un grafico con scale logaritmiche su entrambi gli assi, impostando ticks personalizzati per evidenziare valori critici.
# Evidenzia con un’annotazione automatica il punto massimo di y.
# Crea una matrice 5x5 casuale e visualizzala come heatmap con palette diverging (coolwarm) e annotazioni dei valori.

x = np.logspace(0.1, 2, 100) 
random_noise = np.random.uniform(0.8, 1.2, size=100)
y = x**2 * random_noise

fig, axs = plt.subplots(1, 2, figsize=(12, 5))

#NB quando lavoro con axes e la posizione dei grafici i comandi sono diversi

axs[0].set_xscale("log")
axs[0].set_yscale("log")
axs[0].set_xticks([0.1, 1, 10, 100])
axs[0].set_xticklabels(["0.1", "1", "10", "100"])
axs[0].set_yticks([0.1, 1, 10, 100, 1000, 10000])
axs[0].set_yticklabels(["0.1", "1", "10", "100", "1000", "10000"])
axs[0].set_title("Grafico con scale logaritmiche")
axs[0].grid(True, which="both", linestyle="--", alpha=0.5)

max_idx = np.argmax(y)
axs[0].scatter(x[max_idx], y[max_idx], color='red', zorder=5)
axs[0].annotate(
    f"Max: ({x[max_idx]:.1f}, {y[max_idx]:.1f})",
    xy=(x[max_idx], y[max_idx]),
    xytext=(x[max_idx]*1.3, y[max_idx]*0.8),
    arrowprops=dict(facecolor='red', arrowstyle='->'),
    fontsize=8, color='red'
)

matrix = np.random.rand(5,5)
sns.heatmap(matrix, annot=True, cmap="coolwarm", center=0.5, ax=axs[1])
axs[1].set_title("Colormap di matrice 5x5")
plt.show()

# Esercizio 3
# Crea un DataFrame con 10 giorni di dati: colonne Date, Vendite e Profitto.
# Disegna un subplot con serie temporali di vendite e profitto.
# Crea un subplot scatter Vendite vs Profitto con annotazioni automatiche delle date.
# Nel terzo subplot, disegna una funzione sin(2πft) e aggiungi uno slider che modifica la frequenza f in tempo reale.
# Mantieni titoli chiari, griglia e legenda per tutti i subplot.

from matplotlib.widgets import Slider

# Dati simulati
dates = pd.date_range("2025-01-01", periods=10)
vendite = np.random.randint(100, 500, size=10)
profitto = vendite * np.random.uniform(0.1, 0.5, size=10)
df = pd.DataFrame({"Date": dates, "Vendite": vendite, "Profitto": profitto})

# Figura con 3 subplot verticali
fig, axs = plt.subplots(3, 1, figsize=(10, 10))
plt.subplots_adjust(hspace=0.6)

# Subplot 1: Serie temporali
axs[0].plot(df["Date"], df["Vendite"], label="Vendite", marker='o', color='b')
axs[0].plot(df["Date"], df["Profitto"], label="Profitto", marker='s', color='g')
axs[0].set_title("Andamento giornaliero: Vendite e Profitto")
axs[0].set_xlabel("Data")
axs[0].set_ylabel("Valore (€)")
axs[0].legend()
axs[0].grid(True, linestyle="--", alpha=0.5)

# Subplot 2: Scatter Vendite vs Profitto con annotazioni
axs[1].scatter(df["Vendite"], df["Profitto"], color='orange', s=80)

# annotazione dinamica che scorre riga per irga il dafataframe e scrive il valore nel punto esatto del grafico
# con texcords gli dico di non scrivere esattamente nel punto, ma di spostarsi di 5 pixel a destra e in alto
for i, row in df.iterrows():
    axs[1].annotate(
        row["Date"].strftime("%d-%b"),
        (row["Vendite"], row["Profitto"]),
        textcoords="offset points", xytext=(5,5),
        fontsize=8, color='black'
    )
axs[1].set_title("Vendite vs Profitto con annotazioni delle date")
axs[1].set_xlabel("Vendite (€)")
axs[1].set_ylabel("Profitto (€)")
axs[1].grid(True, linestyle="--", alpha=0.5)

# Subplot 3: sin(2πft) con slider per f

#creazione del segnale con tempo da 0 e 2 secondi 
t = np.linspace(0, 2, 200)

# imposto la seuqenza iniziale
f_init = 1.0

# salvo l'ogetto linea con la frequenza iniziale per aggiornarla dopo
sin_line, = axs[2].plot(t, np.sin(2*np.pi*f_init*t), lw=2, color='purple')
axs[2].set_title("sin(2πft) – frequenza controllata da slider")
axs[2].set_xlabel("Tempo (s)")
axs[2].set_ylabel("Ampiezza")
axs[2].grid(True)

# creazione slider: 0.2 posizione orizzontale, 0.03 posizione verticale, 0.6 larghezza e 0.03 altezza
slider_ax = plt.axes([0.2, 0.03, 0.6, 0.03])
# slider che va da un minimo di 0.1 a un massimo di 5.0 con un valore iniziale di 1.0
freq_slider = Slider(slider_ax, "Frequenza f", 0.1, 5.0, valinit=f_init)

#funzione di aggiornamento dello slider, prende il valore attuale e aggiorna solo Y
def update(val):
    f = freq_slider.val
    sin_line.set_ydata(np.sin(2 * np.pi * f * t))
    fig.canvas.draw_idle()

# collegamento tra slider e funzione
freq_slider.on_changed(update)

plt.tight_layout(rect=[0,0.05,1,1])
plt.show()