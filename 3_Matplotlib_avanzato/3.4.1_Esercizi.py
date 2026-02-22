# Esercizio 1
# Vendite settimanali: annota il massimo con freccia e marker.

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# Dati simulati
settimane = pd.date_range("2025-01-01", periods=12, freq="W")
vendite = np.random.randint(200, 800, size=12)

# Trova il massimo
idx_max = np.argmax(vendite)
val_max = vendite[idx_max]

# Grafico
plt.figure(figsize=(8,5))
plt.plot(settimane, vendite, marker='o', color='royalblue', linewidth=2)
plt.title("Vendite Settimanali con Annotazione del Massimo")
plt.xlabel("Settimana")
plt.ylabel("Vendite (€)")
plt.grid(True, linestyle='--', alpha=0.5)

# Annotazione del massimo
plt.scatter(settimane[idx_max], val_max, color='red', s=100, zorder=5, label="Massimo")
plt.annotate(
    f"Massimo: {val_max}€",
    xy=(settimane[idx_max], val_max),
    xytext=(settimane[idx_max], val_max + 50),
    arrowprops=dict(facecolor='red', arrowstyle='->'),
    ha='center', color='red'
)
plt.legend()
plt.tight_layout()
plt.show()

# Esercizio 2
# Serie sportiva: evidenzia le vittorie con marker verdi e aggiungi annotazione sulla serie più lunga di successi.

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Simuliamo risultati (1 = vittoria, 0 = sconfitta)
np.random.seed(42)
risultati = np.random.choice([0, 1], size=20, p=[0.4, 0.6])
giornate = np.arange(1, 21)

# Trova la serie più lunga di vittorie consecutive
serie = []
corrente = 0
for r in risultati:
    if r == 1:
        corrente += 1
    else:
        serie.append(corrente)
        corrente = 0
serie.append(corrente)
serie_max = max(serie)
fine_serie = np.where(np.convolve(risultati, np.ones(serie_max, dtype=int), 'valid') == serie_max)[0][0] + serie_max
inizio_serie = fine_serie - serie_max + 1

# Grafico
plt.figure(figsize=(9,5))
plt.plot(giornate, risultati, drawstyle='steps-mid', color='gray', lw=2)
plt.scatter(giornate[risultati==1], risultati[risultati==1], color='green', s=100, label='Vittoria')
plt.scatter(giornate[risultati==0], risultati[risultati==0], color='red', s=100, label='Sconfitta')

# Evidenzia la serie più lunga di vittorie
plt.axvspan(inizio_serie, fine_serie, color='lime', alpha=0.2, label='Serie più lunga')

# Annotazione
plt.annotate(
    f"Serie di {serie_max} vittorie",
    xy=(fine_serie, 1),
    xytext=(fine_serie-4, 1.3),
    arrowprops=dict(facecolor='green', arrowstyle='->'),
    fontsize=10, color='green'
)

plt.title("Serie Sportiva – Vittorie Evidenziate")
plt.xlabel("Giornata")
plt.ylabel("Risultato (1=Vittoria, 0=Sconfitta)")
plt.ylim(-0.2, 1.5)
plt.grid(True, linestyle='--', alpha=0.5)
plt.legend()
plt.tight_layout()
plt.show()

# Esercizio 3
# Dati finanziari: aggiungi testi statici che mostrino zone di guadagno e perdita, più annotazione sul valore più recente.

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Simuliamo prezzi giornalieri
np.random.seed(0)
date = pd.date_range("2025-01-01", periods=60)
prezzi = 100 + np.cumsum(np.random.randn(60))

# Calcola variazioni rispetto al valore iniziale
iniziale = prezzi[0]
variazioni = prezzi - iniziale

# Grafico
plt.figure(figsize=(10,6))
plt.plot(date, prezzi, color='steelblue', linewidth=2, label="Prezzo")
plt.fill_between(date, prezzi, iniziale, where=(prezzi >= iniziale),
                 color='green', alpha=0.2, label='Zona di guadagno')
plt.fill_between(date, prezzi, iniziale, where=(prezzi < iniziale),
                 color='red', alpha=0.2, label='Zona di perdita')

# Annotazione sul valore più recente
ultimo_valore = prezzi[-1]
plt.scatter(date[-1], ultimo_valore, color='black', s=100, zorder=5)
plt.annotate(
    f"Valore attuale: {ultimo_valore:.2f}",
    xy=(date[-1], ultimo_valore),
    xytext=(date[-15], ultimo_valore + 3),
    arrowprops=dict(facecolor='black', arrowstyle='->'),
    fontsize=10, color='black'
)

# Testi statici
plt.text(date[5], iniziale + 5, "Zona di Guadagno", color='green', fontsize=10)
plt.text(date[5], iniziale - 5, "Zona di Perdita", color='red', fontsize=10)

plt.title("Andamento Finanziario con Zone di Guadagno e Perdita")
plt.xlabel("Data")
plt.ylabel("Prezzo (€)")
plt.legend()
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.show()