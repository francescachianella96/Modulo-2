#Esempio 1
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 10, 100)
y = np.sin(x) * np.exp(-0.1 * x)

fig, ax = plt.subplots()
ax.plot(x, y, label="Serie attenuata")

# Trovo il massimo
max_idx = np.argmax(y)
ax.plot(x[max_idx], y[max_idx], 'ro')

# Annotazione dinamica
ax.annotate(
    f'Massimo: {y[max_idx]:.2f}',
    xy=(x[max_idx], y[max_idx]),
    xytext=(x[max_idx]+1, y[max_idx]+0.2),
    arrowprops=dict(facecolor='black', shrink=0.05),
    fontsize=10, bbox=dict(boxstyle="round,pad=0.3", fc="yellow", alpha=0.3)
)

ax.set_title("Annotazione dinamica sul massimo")
ax.legend()
plt.show()

#Esempio 2
import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 20, 200)
y = np.cos(x) + 0.1 * x

fig, ax = plt.subplots()
ax.plot(x, y, color="blue")

# Aggiungo testo statico
ax.text(5, 1.5, "Zona di stabilità", fontsize=12, color="green", 
        bbox=dict(facecolor="white", alpha=0.6))

# Aggiungo testo dinamico
ax.text(x[-1], y[-1], f"Valore finale: {y[-1]:.2f}", fontsize=10, 
        ha="right", va="bottom", color="red")

ax.set_title("Testi statici e dinamici")
plt.show()

#Esempio 3
import matplotlib.pyplot as plt
import numpy as np

x = np.arange(0, 50, 1)
y = np.random.normal(loc=10, scale=3, size=len(x))

fig, ax = plt.subplots()
ax.plot(x, y, label="Misure")

# Marker automatici per valori sopra soglia
soglia = 15
mask = y > soglia
ax.plot(x[mask], y[mask], 'ro', label="Superamento soglia")

ax.axhline(soglia, color="red", linestyle="--", label="Soglia")

ax.set_title("Marker automatici per soglia")
ax.legend()
plt.show()

#Esempio 4
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

date_rng = pd.date_range(start="2023-01-01", periods=30, freq="D")
values = np.cumsum(np.random.randn(len(date_rng))) + 50

df = pd.DataFrame({"Data": date_rng, "Valori": values})

fig, ax = plt.subplots(figsize=(10,5))
ax.plot(df["Data"], df["Valori"], marker="o")

# Annotazioni dinamiche su minimo e massimo
min_idx = df["Valori"].idxmin()
max_idx = df["Valori"].idxmax()

ax.annotate("Minimo", xy=(df["Data"][min_idx], df["Valori"][min_idx]),
            xytext=(df["Data"][min_idx], df["Valori"][min_idx]-5),
            arrowprops=dict(arrowstyle="->", color="blue"))

ax.annotate("Massimo", xy=(df["Data"][max_idx], df["Valori"][max_idx]),
            xytext=(df["Data"][max_idx], df["Valori"][max_idx]+5),
            arrowprops=dict(arrowstyle="->", color="red"))

ax.set_title("Annotazioni dinamiche su serie temporale")
plt.show()
