import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

dates = pd.date_range("2023-01-01", periods=30)
sales = np.random.randint(50,300, size=30)

df= pd.DataFrame({
    "Date": dates,
    "Sales": sales
}).set_index("Date")

# Esempio 1 - creazione grafico con personalizzazione

fig, ax = plt.subplots(figsize=(10,5))
ax.plot(df.index, df["Sales"], color="blue", linestyle="-", marker="o", label="Vendite giornaliere")
ax.set_title("Vendite giornaliere - Gennaio 2023")
ax.set_xlabel("Data")
ax.set_ylabel("Vendite")
ax.grid(True)
ax.legend()
plt.show()

# Esempio 2 - Aggiunta colonna di forecast

forecast = df["Sales"] * np.random.uniform(0.9, 1.1, size=len(df))
df["Forecast"] = forecast

# Grafico multi-line
fig, ax = plt.subplots(figsize=(10,6))
ax.plot(df.index, df["Sales"], color="blue", marker="o", label="Vendite reali")
ax.plot(df.index, df["Forecast"], color="orange", linestyle="--", label="Forecast")
ax.fill_between(df.index, df["Sales"], df["Forecast"], color="gray", alpha=0.2)
ax.set_title("Confronto Vendite Reali vs Forecast")
ax.set_xlabel("Data")
ax.set_ylabel("Vendite")
ax.grid(True)
ax.legend()
plt.show()

#Esempio 3 - Creazione subplot per più metriche
df["Revenue"] = df["Sales"] * np.random.randint(10, 20, size=len(df))
df["Units"] = np.random.randint(5, 15, size=len(df))

fig, axs = plt.subplots(2, 2, figsize=(12,8))
axs[0,0].plot(df.index, df["Sales"], color="blue"); axs[0,0].set_title("Vendite")
axs[0,1].bar(df.index, df["Units"], color="green"); axs[0,1].set_title("Unità vendute")
axs[1,0].plot(df.index, df["Revenue"], color="red"); axs[1,0].set_title("Fatturato")
axs[1,1].scatter(df["Sales"], df["Revenue"], color="purple"); axs[1,1].set_title("Vendite vs Fatturato")

for ax in axs.flat:
    ax.grid(True)
    ax.tick_params(axis='x', rotation=45)
plt.tight_layout()
plt.show()

#tight layout fa sì che le etichette e i titoli non si sovrappongono

#Esempio 4
categories = ["A", "B", "C", "D"]
df_cat = pd.DataFrame({
    "Category": np.random.choice(categories, size=50),
    "Value": np.random.randint(10, 100, size=50)
})

fig, ax = plt.subplots(figsize=(8,6))
colors = {"A":"red","B":"blue","C":"green","D":"orange"}
for cat in categories:
    subset = df_cat[df_cat["Category"]==cat]
    ax.scatter(subset.index, subset["Value"], label=cat, color=colors[cat], s=subset["Value"])
ax.set_title("Distribuzione valori per categoria")
ax.set_xlabel("Index")
ax.set_ylabel("Value")
ax.legend()
plt.show()

#Esempio 5
df_hourly = pd.DataFrame({
    "Datetime": pd.date_range("2023-01-01", periods=24, freq="H"),
    "Traffic": np.random.randint(50, 300, size=24)
}).set_index("Datetime")

df_hourly["Rolling_mean"] = df_hourly["Traffic"].rolling(3, min_periods=1).mean()

fig, ax = plt.subplots(figsize=(12,5))
ax.plot(df_hourly.index, df_hourly["Traffic"], marker="o", label="Traffico orario")
ax.plot(df_hourly.index, df_hourly["Rolling_mean"], linestyle="--", color="red", label="Media mobile 3h")
ax.axhline(df_hourly["Traffic"].mean(), color="green", linestyle=":", label="Media totale")
for i, val in enumerate(df_hourly["Traffic"]):
    if val > 250:
        ax.annotate(f"{val}", xy=(df_hourly.index[i], val), xytext=(0,5), textcoords="offset points")
ax.set_title("Traffico orario e media mobile")
ax.set_xlabel("Ora")
ax.set_ylabel("Traffico")
ax.grid(True)
ax.legend()
plt.show()