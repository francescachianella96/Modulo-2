import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import pandas as pd

# esempio 1 - scale logaritmiche con dati sporchi

data = {
    "Azienda": ["A", "B", "C", "D", "E"],
    "Capitalizzazione": [1.2e6, None, 5.5e9, 3.4e3, 2.1e11] 
}

df = pd.DataFrame(data)
df_clean = df.dropna()

fig, ax = plt.subplots()
ax.bar(df_clean["Azienda"], df_clean["Capitalizzazione"], color="skyblue")
ax.set_yscale("log")

# per creare un formatter serve sempre fare la funzione
def billions(x, pos):
    if x >= 1e9: return f'{x/1e9:.1f}B'
    if x >= 1e6: return f'{x/1e6:.1f}M'
    if x >= 1e3: return f'{x/1e3:.1f}K'
    return str(int(x))

ax.yaxis.set_major_formatter(ticker.FuncFormatter(billions))
ax.set_ylabel("Capitalizzazione")
ax.set_title("Capitalizzazione mercato (scala log)")

plt.show()

# Esercizio 2 - grafico con date e tick specifici

date_rng = pd.date_range(start="2023-01-01", end="2023-02-28", freq="D")
cases = np.exp(np.linspace(0.1, 0.5, len(date_rng))) *100

df = pd.DataFrame({"Date": date_rng, "Casi": cases})

fig, ax = plt.subplots(figsize= (10,5))
ax.plot(df["Date"], df["Casi"], color="red")

ax.set_yscale("log")

import matplotlib.dates as mdates

ax.xaxis.set_major_locator(mdates.WeekdayLocator(byweekday=0))
ax.xaxis.set_major_formatter(mdates.DateFormatter("%d-%b"))

ax.set_yticks([100, 1000, 100000, 1000000])
ax.get_yaxis().set_major_formatter(plt.FuncFormatter(lambda x, _: f"{int(x)}"))

ax.set_title("Crescita giornaliera dei casi (scala log)")
ax.set_xlabel("Data")
ax.set_ylabel("Casi confermati")
ax.grid(True, which="both", linestyle="--")

plt.show()