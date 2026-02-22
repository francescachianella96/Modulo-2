# Esempio 1 - serie temporali granulari

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

date_rng = pd.date_range(start="2023-01-01", end="2023-06-30", freq="D")
consumo = np.random.randint(100, 500, size=len(date_rng))

date_months = pd.date_range(start="2023-01-01", end="2023-06-30", freq="ME")
produzione = np.random.randint(2000, 6000, size=len(date_months))

df_daily = pd.DataFrame({"Data": date_rng, "Consumo": consumo})
df_monthly = pd.DataFrame({"Data": date_months, "Produzione": produzione})

fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(df_daily["Data"], df_daily["Consumo"], label="Consumo giornaliero", alpha=0.6)
ax.scatter(df_monthly["Data"], df_monthly["Produzione"], color="red", label="Produzione mensile")
ax.set_title("Serie con granularità diverse")
ax.set_xlabel("Data")
ax.set_ylabel("Valori")
ax.legend()
plt.show()

# Esempio 2 - media mobile e smoothing

date_rng = pd.date_range(start="2023-01-01", end="2023-06-30", freq="D")
vendite = np.linspace(100, 500, len(date_rng)) + np.random.normal(0,30, len(date_rng))
df = pd.DataFrame({"Data": date_rng, "Vendite": vendite})

# aggiunta di due colonne che creano la media mobile a 7 e 30 gg
df["MA7"] = df["Vendite"].rolling(window=7).mean()
df["MA30"] = df["Vendite"].rolling(window=30).mean()

fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(df["Data"], df["MA7"], label="Media mobile a 7 giorni", color="red")
ax.plot(df["Data"], df["MA30"], label="Media mobile a 30 giorni", color="green")
ax.set_title("Smussamento con medie mobili")
ax.set_xlabel("Data")
ax.set_ylabel("Vendite")
ax.legend()
plt.show()
