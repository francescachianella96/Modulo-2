# #Esempio 1

# import matplotlib.pyplot as plt
# import numpy as np

# # Dataset enorme simulato
# x = np.random.rand(10000000).astype(np.float32)  # float32 per ridurre memoria
# y = np.random.rand(10000000).astype(np.float32)

# # Campionamento intelligente: estraggo 50.000 punti casuali
# idx = np.random.choice(len(x), size=50000, replace=False)
# x_sample = x[idx]
# y_sample = y[idx]

# # Grafico ottimizzato
# plt.figure(figsize=(10,6))
# plt.scatter(x_sample, y_sample, s=3, alpha=0.4)
# plt.title("Analisi di un dataset enorme con ottimizzazione memoria e campionamento")
# plt.xlabel("Variabile X")
# plt.ylabel("Variabile Y")
# plt.show()

# #Esempio 2

# import dask.dataframe as dd
# import matplotlib.pyplot as plt

# # Lettura dataset distribuito
# df = dd.read_csv("transazioni_grandi.csv")

# # Calcolo di medie mobili su blocchi
# df['media_mobile'] = df['prezzo'].rolling(1000).mean()

# # Aggregazione dei volumi giornalieri
# volumi_giornalieri = df.groupby('data')['volume'].sum().compute()

# # Plot ottimizzato: grafico line e barre
# plt.figure(figsize=(12,6))
# plt.plot(df['data'].compute(), df['media_mobile'].compute(), label="Media Mobile")
# plt.bar(volumi_giornalieri.index, volumi_giornalieri.values, alpha=0.3, label="Volume")
# plt.title("Analisi transazioni con Dask: media mobile e volumi")
# plt.xlabel("Data")
# plt.ylabel("Prezzo / Volume")
# plt.legend()
# plt.show()

# #Esempio 3

# import pandas as pd
# import numpy as np
# import matplotlib.pyplot as plt

# # Simulazione dataset: prezzi giornalieri
# np.random.seed(42)
# tickers = [f"Titolo_{i}" for i in range(100)]
# dates = pd.date_range(start="2018-01-01", end="2023-12-31")
# data = np.random.rand(len(dates), len(tickers)).astype(np.float32) * 100

# df = pd.DataFrame(data, index=dates, columns=tickers)

# # Ottimizzazione: calcolo rendimenti giornalieri solo su un campione di titoli
# sample_tickers = np.random.choice(tickers, size=10, replace=False)
# df_sample = df[sample_tickers].pct_change().dropna()

# # Heatmap correlazioni (visualizzazione ottimizzata)
# import seaborn as sns
# corr_matrix = df_sample.corr()

# plt.figure(figsize=(10,8))
# sns.heatmap(corr_matrix, cmap="coolwarm", center=0, annot=True, fmt=".2f")
# plt.title("Correlazione campione titoli")
# plt.show()

# # Visualizzazione frontiera efficiente semplificata
# mean_returns = df_sample.mean()
# cov_matrix = df_sample.cov()
# num_portfolios = 5000
# results = np.zeros((3, num_portfolios))

# for i in range(num_portfolios):
#     weights = np.random.random(len(sample_tickers))
#     weights /= np.sum(weights)
#     port_return = np.sum(weights * mean_returns)
#     port_std = np.sqrt(np.dot(weights.T, np.dot(cov_matrix, weights)))
#     results[0,i] = port_std
#     results[1,i] = port_return
#     results[2,i] = port_return / port_std  # Sharpe ratio

# plt.figure(figsize=(10,6))
# plt.scatter(results[0,:], results[1,:], c=results[2,:], cmap='viridis', alpha=0.5)
# plt.xlabel("Rischio (Deviazione Std)")
# plt.ylabel("Rendimento Atteso")
# plt.title("Frontiera efficiente: campione titoli")
# plt.colorbar(label="Sharpe Ratio")
# plt.show()