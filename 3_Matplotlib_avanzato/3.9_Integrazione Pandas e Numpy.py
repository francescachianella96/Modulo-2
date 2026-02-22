# esempio 1- creazione lineplot da numpy

import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(0, 10, 300)
y = np.sin(2*t) + 0.2*np.random.randn(300)

plt.figure(figsize=(10,5))
plt.plot(t, y, label="Segnale rumoroso")
plt.title("Line plot generato da numpy")
plt.xlabel("Tempo")
plt.ylabel("Valore")
plt.legend()
plt.show()

# esempio 2 - metodo plt direttamente da pandas

import pandas as pd

dates = pd.date_range("2025-01-01", "28-02-2025", freq="D")
sales = np.random.randint(50, 200, len(dates))
df = pd.DataFrame({"Data": dates, "Vendite": sales})

df.plot(x="Data", y="Vendite", marker ="o", linestyle="-", figsize=(10,5))
plt.title("Serie temporale di vendite giornaliere")
plt.xlabel("Data")
plt.ylabel("Vendite")
plt.grid(True)
plt.show()

# esempio 3 - integrazione pandas e numpy

dates = pd.date_range("2025-01-01", "2025-03-31", freq="D")
sales = 100 + 10*np.sin(np.linspace(0,8,len(dates))) + np.random.randint(len(dates))*5

df = pd.DataFrame({"Data":dates, "Vendite": sales})

df["MA7"] = df["Vendite"].rolling(7).mean()
df["STD7"] = df["Vendite"].rolling(7).std()

plt.figure(figsize=(12,6))
plt.plot(df["Data"], df["Vendite"], label="Vendite giornaliere")
plt.plot(df["Data"], df["MA7"], color="red", label="Media mobile 7 gionri")
plt.fill_between(df["Data"], df["MA7"] - df["STD7"], df["MA7"] + df["STD7"], color="red", alpha=0.2, label="1σ")
plt.title("Vendite e trend smussato con banda di deviazione")
plt.xlabel("Data")
plt.ylabel("Vendite")
plt.legend()
plt.show()

#Esempio 4
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

data = np.random.rand(6,6)
df = pd.DataFrame(data, columns=list("ABCDEF"), index=list("123456"))

plt.figure(figsize=(8,6))
plt.matshow(df.values, fignum=1, cmap="plasma")
plt.colorbar()
plt.title("Heatmap da DataFrame Pandas")
plt.show()