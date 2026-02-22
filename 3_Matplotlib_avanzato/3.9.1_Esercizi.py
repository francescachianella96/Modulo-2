# # Esercizio 1

# # Serie temporale sintetica avanzata: genera tre serie temporali con trend differenti e rumore casuale, calcola medie mobili e deviazioni standard e visualizza con bande di deviazione.

# import numpy as np
# import pandas as pd
# import matplotlib.pyplot as plt

# np.random.seed(42)

# # Generazione date
# dates = pd.date_range("2025-01-01", periods=90, freq='D')

# # Generazione serie con trend differenti e rumore
# s1 = np.linspace(50,100,90) + np.random.normal(0,5,90)
# s2 = np.linspace(20,60,90) + np.random.normal(0,8,90)
# s3 = 80 + 10*np.sin(np.linspace(0,6*np.pi,90)) + np.random.normal(0,3,90)

# df_series = pd.DataFrame({"S1": s1, "S2": s2, "S3": s3}, index=dates)

# # Medie mobili e deviazione standard
# for col in df_series.columns:
#     df_series[f"{col}_MA7"] = df_series[col].rolling(7, min_periods=1).mean()
#     df_series[f"{col}_STD7"] = df_series[col].rolling(7, min_periods=1).std()
#     df_series[f"{col}_MA14"] = df_series[col].rolling(14, min_periods=1).mean()
#     df_series[f"{col}_STD14"] = df_series[col].rolling(14, min_periods=1).std()

# # Grafico con bande di deviazione
# plt.figure(figsize=(12,6))
# for col in ["S1","S2","S3"]:
#     plt.plot(df_series.index, df_series[f"{col}_MA7"], label=f"{col} MA7")
#     plt.fill_between(df_series.index,
#                      df_series[f"{col}_MA7"]-df_series[f"{col}_STD7"],
#                      df_series[f"{col}_MA7"]+df_series[f"{col}_STD7"],
#                      alpha=0.2)

# plt.title("Serie temporali con media mobile e deviazione standard")
# plt.xlabel("Data")
# plt.ylabel("Valori")
# plt.legend()
# plt.tight_layout()
# plt.show()

# # Esercizio 2

# # Analisi di vendite multi-prodotto: simula vendite giornaliere di 5 prodotti per 3 mesi, aggrega settimanalmente e calcola percentuale di variazione settimana-su-settimana.

# products = [f"Prodotto {i}" for i in range(1,6)]
# dates = pd.date_range("2025-01-01", periods=90, freq='D')

# data = np.random.randint(50,200, size=(90,5))
# df_sales = pd.DataFrame(data, columns=products, index=dates)

# # Aggregazione settimanale
# weekly_sales = df_sales.resample('W').sum()

# # Percentuale variazione settimana-su-settimana
# pct_change = weekly_sales.pct_change()*100

# # Grafico combinato
# plt.figure(figsize=(12,6))
# for col in weekly_sales.columns:
#     plt.plot(weekly_sales.index, weekly_sales[col], marker='o', label=col)

# # Annotazioni sui picchi
# for col in weekly_sales.columns:
#     max_idx = weekly_sales[col].idxmax()
#     max_val = weekly_sales[col].max()
#     plt.annotate(f"{int(max_val)}", xy=(max_idx, max_val), xytext=(max_idx, max_val+10),
#                  arrowprops=dict(facecolor='black', arrowstyle="->"))

# plt.title("Vendite settimanali multi-prodotto con picchi evidenziati")
# plt.xlabel("Settimana")
# plt.ylabel("Unità vendute")
# plt.legend()
# plt.tight_layout()
# plt.show()

# # Esercizio 3

# # Heatmap avanzata: genera matrice di correlazione di 6 variabili casuali, visualizza con annotazioni numeriche, marker per valori > 0.8 e colorbar personalizzata.

# import seaborn as sns

# np.random.seed(42)
# df_corr = pd.DataFrame(np.random.rand(100,6), columns=list("ABCDEF"))
# corr_matrix = df_corr.corr()

# plt.figure(figsize=(8,6))
# sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=".2f", cbar_kws={'label': 'Correlazione'})

# # Marker per valori > 0.8
# rows, cols = np.where(corr_matrix.values > 0.8)
# for r,c in zip(rows, cols):
#     plt.scatter(c+0.5, r+0.5, s=200, facecolors='none', edgecolors='black', linewidths=2)

# plt.title("Heatmap correlazioni variabili con valori >0.8 evidenziati")
# plt.show()

# print("Analisi: valori elevati (>0.8) indicano forte correlazione tra alcune variabili, da considerare per possibili riduzioni dimensionali o insight di feature simili.")

# # Esercizio 4

# # Dashboard sintetica: combina line plot, scatter plot e heatmap in un unico script usando dati sintetici di vendite, temperatura e numero di ordini; salva grafico in PNG e PDF.

# np.random.seed(42)
# dates = pd.date_range("2025-01-01", periods=30)
# sales = np.random.randint(50,150,30)
# temperature = np.random.uniform(10,30,30)
# orders = np.random.randint(5,20,30)

# fig, axs = plt.subplots(2,2, figsize=(12,10))

# # Line plot vendite
# axs[0,0].plot(dates, sales, color='blue', marker='o')
# axs[0,0].set_title("Vendite giornaliere")

# # Scatter temperature vs ordini
# axs[0,1].scatter(temperature, orders, color='red')
# axs[0,1].set_xlabel("Temperatura (°C)")
# axs[0,1].set_ylabel("Ordini")
# axs[0,1].set_title("Temperature vs Ordini")

# # Heatmap vendite vs giorni vs ordini
# data_heat = np.random.randint(0,20,(10,10))
# sns.heatmap(data_heat, ax=axs[1,0], cmap='YlGnBu')
# axs[1,0].set_title("Heatmap vendite/ordini (esempio)")

# # Nascondo subplot vuoto
# axs[1,1].axis('off')

# plt.tight_layout()
# plt.savefig("dashboard_sintetica.png", dpi=300)
# plt.savefig("dashboard_sintetica.pdf")
# plt.show()