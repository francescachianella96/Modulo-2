# Esercizio 1 — Consegna

# Bilanci aziendali: dataset con bilanci da microimprese a multinazionali.
# Normalizza le unità (migliaia vs milioni), rimuovi valori mancanti, crea grafico a barre prima in scala lineare e poi in scala logaritmica.
# Definisci ticks per milioni e miliardi con abbreviazioni (M, B) e scrivi una breve analisi sulle differenze di leggibilità tra le due scale.

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Creazione dataset fittizio
companies = ["Micro", "Piccola", "Media", "Grande", "Multinazionale"]
units = ["K", "K", "M", "M", "B"]  # K = migliaia, M = milioni, B = miliardi
balance_raw = [500, 2000, 50, 200, 5]  # valori corrispondenti alle unità

df = pd.DataFrame({"Company": companies, "Balance": balance_raw, "Unit": units})

# Normalizzazione in unità EUR
def normalize(value, unit):
    if unit=="K": return value*1_000
    elif unit=="M": return value*1_000_000
    elif unit=="B": return value*1_000_000_000
    return value

df["Balance_EUR"] = df.apply(lambda row: normalize(row["Balance"], row["Unit"]), axis=1)

# Rimuovo eventuali valori mancanti
df.dropna(subset=["Balance_EUR"], inplace=True)

# Grafico a barre - scala lineare
fig, ax = plt.subplots(figsize=(8,5))
ax.bar(df["Company"], df["Balance_EUR"], color='skyblue')
ax.set_title("Bilanci aziendali - scala lineare")
ax.set_ylabel("Balance (EUR)")

# Definisco ticks personalizzati
ticks_lin = [1e3, 1e6, 1e9]
labels_lin = ["1K", "1M", "1B"]
ax.set_yticks(ticks_lin)
ax.set_yticklabels(labels_lin)

plt.tight_layout()
plt.show()

# Grafico a barre - scala logaritmica
fig, ax = plt.subplots(figsize=(8,5))
ax.bar(df["Company"], df["Balance_EUR"], color='orange')
ax.set_title("Bilanci aziendali - scala logaritmica")
ax.set_ylabel("Balance (EUR)")
ax.set_yscale("log")
ticks_log = [1e3, 1e6, 1e9]
labels_log = ["1K", "1M", "1B"]
ax.set_yticks(ticks_log)
ax.set_yticklabels(labels_log)

plt.tight_layout()
plt.show()

# Analisi:
print("Analisi:")
print("In scala lineare, i valori delle microimprese risultano quasi invisibili rispetto alle multinazionali.")
print("In scala logaritmica, tutti i valori sono leggibili e le differenze relative tra piccole e grandi imprese sono più evidenti.")

# Esercizio 2 — Consegna

# Serie epidemica: pulisci date e rimuovi duplicati in un dataset giornaliero di nuovi casi.
# Traccia i nuovi casi in scala logaritmica, imposta ticks temporali solo all’inizio di ogni settimana e aggiungi ticks verticali per soglie cliniche (100, 1.000, 10.000).
# Confronta la percezione della crescita tra scala lineare e log.

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Creazione dataset fittizio
dates = pd.date_range("2025-01-01", periods=60, freq="D")
new_cases = np.random.poisson(lam=200, size=60) + np.linspace(0, 2000, 60).astype(int)
df_epidemic = pd.DataFrame({"date": dates, "new_cases": new_cases})

# Pulizia e rimozione duplicati
df_epidemic.drop_duplicates(subset="date", inplace=True)
df_epidemic.sort_values("date", inplace=True)

# Grafico scala lineare
fig, ax = plt.subplots(figsize=(12,5))
ax.plot(df_epidemic["date"], df_epidemic["new_cases"], color='blue', marker='o')
ax.set_title("Nuovi casi - scala lineare")
ax.set_ylabel("Nuovi casi")
# Ticks settimanali
ax.set_xticks(df_epidemic["date"][::7])
ax.set_xticklabels([d.strftime("%Y-%m-%d") for d in df_epidemic["date"][::7]], rotation=45)
# Linee soglie cliniche
for threshold in [100, 1000, 10000]:
    ax.axhline(threshold, color='red', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.show()

# Grafico scala logaritmica
fig, ax = plt.subplots(figsize=(12,5))
ax.plot(df_epidemic["date"], df_epidemic["new_cases"], color='green', marker='o')
ax.set_title("Nuovi casi - scala logaritmica")
ax.set_ylabel("Nuovi casi (log)")
ax.set_yscale("log")
ax.set_xticks(df_epidemic["date"][::7])
ax.set_xticklabels([d.strftime("%Y-%m-%d") for d in df_epidemic["date"][::7]], rotation=45)
# Linee soglie cliniche
for threshold in [100, 1000, 10000]:
    ax.axhline(threshold, color='red', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.show()

print("Analisi:")
print("La scala lineare mostra i picchi iniziali poco visibili rispetto ai valori alti.")
print("La scala logaritmica permette di percepire meglio la crescita relativa e confrontare tutte le fasi dell’epidemia.")