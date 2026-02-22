# # Esercizio 1
# # Genera un dataset di almeno 5 milioni di punti simulati.

# # Applica tecniche di campionamento o binning per creare un grafico leggibile senza saturare memoria e CPU.

# # Sperimenta la conversione dei dati a tipi più leggeri (float32 o int16) e valuta l’impatto sul consumo di memoria.

# import numpy as np
# import pandas as pd
# import matplotlib.pyplot as plt
# import time, sys

# # 1) Genera dataset di ~5 milioni di punti con due variabili x,y e una categoria
# N = 5_000_000
# rng = np.random.default_rng(42)

# # Simulazione: cluster multipli per rendere il plot interessante
# clusters = 6
# points_per_cluster = N // clusters
# xs = []
# ys = []
# cats = []
# for i in range(clusters):
#     cx, cy = rng.normal(loc=i*10.0, scale=0.5, size=1)[0], rng.normal(loc=i*5.0, scale=0.5, size=1)[0]
#     xs.append(rng.normal(loc=cx, scale=1.0, size=points_per_cluster))
#     ys.append(rng.normal(loc=cy, scale=1.0, size=points_per_cluster))
#     cats.append(np.full(points_per_cluster, i, dtype=np.int8))

# x = np.concatenate(xs)
# y = np.concatenate(ys)
# cat = np.concatenate(cats)

# if x.size < N:
#     extra = N - x.size
#     x = np.concatenate([x, rng.normal(size=extra)])
#     y = np.concatenate([y, rng.normal(size=extra)])
#     cat = np.concatenate([cat, np.zeros(extra, dtype=np.int8)])

# # Create DataFrame (default float64)
# df = pd.DataFrame({'x': x, 'y': y, 'cat': cat})
# print("Rows:", len(df))

# # funzione di misurazione memoria
# def mem_usage(df):
#     return df.memory_usage(deep=True).sum() / (1024**2)  # MB

# print("Memory (float64) MB:", mem_usage(df))

# # 2) Conversione tipi: prova float32 e int16 (dove possibile)
# df_opt = df.copy()
# df_opt['x'] = df_opt['x'].astype('float32')
# df_opt['y'] = df_opt['y'].astype('float32')
# df_opt['cat'] = df_opt['cat'].astype('int16') 

# print("Memory (float32/int16) MB:", mem_usage(df_opt))

# # 3) Tecniche di downsampling/summarization per plotting
# # a) Random sampling (es. 200k punti)
# sample_size = 200_000
# t0 = time.time()
# sample_idx = rng.choice(len(df_opt), size=sample_size, replace=False)
# sample = df_opt.iloc[sample_idx]
# print("Sample created in", time.time()-t0, "s")

# # b) Binning / 2D histogram (grid aggregation) -> ottimo per scatter molto denso
# nx, ny = 500, 500
# t0 = time.time()
# counts, xedges, yedges = np.histogram2d(df_opt['x'].values, df_opt['y'].values, bins=[nx, ny])
# print("2D binning in", time.time()-t0, "s; max count in a bin:", counts.max())

# # 4) Plot: confronto tra scatter con sampling e heatmap con binning
# fig, axs = plt.subplots(1, 2, figsize=(14,6))

# axs[0].scatter(sample['x'], sample['y'], s=1, alpha=0.3)
# axs[0].set_title(f"Random sample {sample_size} punti")

# Xc = (xedges[:-1] + xedges[1:]) / 2
# Yc = (yedges[:-1] + yedges[1:]) / 2
# pcm = axs[1].pcolormesh(Xc, Yc, counts.T, shading='auto', rasterized=True)
# axs[1].set_title("2D binning heatmap (500x500)")
# fig.colorbar(pcm, ax=axs[1], label='counts')

# plt.tight_layout()
# plt.show()

# # 5) Alternativa: hexbin (matplotlib)
# plt.figure(figsize=(6,5))
# plt.hexbin(df_opt['x'], df_opt['y'], gridsize=300, bins='log', mincnt=1)
# plt.title("Hexbin (gridsize=300)")
# plt.colorbar(label='log(count)')
# plt.show()

# # Esercizio 2

# # Importa un CSV o dataset di almeno 1 GB utilizzando Dask o Vaex.

# # Esegui calcoli distribuiti: medie mobili, rolling window o aggregazioni su colonne specifiche.

# # Visualizza i risultati con grafici ottimizzati regolando trasparenze, dimensioni dei marker e campionamento.

# from dask import dataframe as dd
# import matplotlib.pyplot as plt
# import numpy as np

# # Parametri
# csv_path = 'path_to_big.csv'  # <- MODIFICA QUI
# # Se il csv è troppo grande, usare blocksize automatico; Dask legge in partizioni
# print("Leggo CSV con Dask (solo se disponibile)...")

# try:
#     ddf = dd.read_csv(csv_path, assume_missing=True, sample=2_000_000)
#     print("Dask dataframe partitions:", ddf.npartitions)
# except Exception as e:
#     print("Errore lettura Dask:", e)
#     # alternativa: vaex (se installato)
#     # try:
#     #     import vaex
#     #     vdf = vaex.open(csv_path)
#     #     print("Vaex dataframe rows:", vdf.count())
#     # except Exception as e2:
#     #     print("Né Dask né Vaex disponibili o file non valido:", e2)
#     #     raise


# # 1) Convert timestamp e set index (se presente)
# if 'timestamp' in ddf.columns:
#     ddf['timestamp'] = dd.to_datetime(ddf['timestamp'])


# # 2) Calcolo di aggregazioni semplici distribuite
# if 'timestamp' in ddf.columns and 'value' in ddf.columns:
#     ddf['date'] = ddf['timestamp'].dt.floor('1D')
#     daily = ddf.groupby('date')['value'].mean().compute()
#     print("Esempio daily mean head:\n", daily.head())

# # 3) Rolling window: uso di map_partitions se rolling per partizione

# # 4) Visualizzazione ottimizzata: campionamento o downsample
# plt.figure(figsize=(10,4))
# plt.plot(daily.index, daily.values, linewidth=0.8, alpha=0.9)
# plt.title("Daily mean (calcolato con Dask)")
# plt.xlabel("Date")
# plt.ylabel("Mean value")
# plt.tight_layout()
# plt.show()

# # 5) Esempio di scatter per grandi dati: usare datashader (se disponibile) oppure random sampling
# try:
#     import datashader as ds
#     import datashader.transfer_functions as tf
#     import colorcet
#     print("Datashader disponibile — usare per scatter densità.")

# except ImportError:
#     print("Datashader non disponibile, useremo hexbin o sampling per plot grandi.")
#     # Esempio: random sample di 200k punti per scatter
#     sample = ddf.sample(frac=0.02).compute()  # attenzione alla memoria
#     plt.figure(figsize=(8,4))
#     plt.hexbin(sample['x_col'], sample['y_col'], gridsize=300, bins='log', mincnt=1)
#     plt.title("Hexbin su sample (Dask -> pandas)")
#     plt.show()

# # Esercizio 3

# # Simula un portafoglio di titoli o variabili multiple su un lungo intervallo temporale (almeno 100 titoli e 5 anni di dati).

# # Calcola rendimenti giornalieri, correlazioni e frontiera efficiente (Markowitz).

# # Realizza heatmap e scatter plot ottimizzati che integrino ottimizzazione grafici, gestione memory footprint, trade-off qualità/prestazioni e workflow scalabile.

# import numpy as np
# import pandas as pd
# import matplotlib.pyplot as plt
# from scipy.optimize import minimize

# # Parametri
# n_tickers = 100
# years = 5
# trading_days = 252
# T = years * trading_days
# rng = np.random.default_rng(0)

# # Simula prezzi con processo geometric brownian motion
# tickers = [f"T{i:03d}" for i in range(n_tickers)]
# dates = pd.bdate_range(end=pd.Timestamp.today(), periods=T) 

# mu = rng.normal(0.08, 0.02, size=n_tickers)  
# sigma = rng.normal(0.20, 0.05, size=n_tickers) 

# dt = 1/trading_days
# log_returns = np.zeros((T, n_tickers), dtype=np.float32)
# for i in range(n_tickers):
#     # daily drift and vol
#     daily_mu = mu[i] * dt
#     daily_sigma = sigma[i] * np.sqrt(dt)
#     eps = rng.normal(loc=daily_mu, scale=daily_sigma, size=T)
#     log_returns[:, i] = eps.astype(np.float32)

# prices = 100.0 * np.exp(np.cumsum(log_returns, axis=0))
# df_prices = pd.DataFrame(prices, index=dates, columns=tickers)

# print("Data shape:", df_prices.shape)
# print("Memory (MB):", df_prices.memory_usage(deep=True).sum()/(1024**2))

# returns = df_prices.pct_change().iloc[1:].astype('float32')

# # Statistiche: media e cov
# mean_daily = returns.mean()
# cov_daily = returns.cov()   

# mean_ann = mean_daily * trading_days
# cov_ann = cov_daily * trading_days

# plt.figure(figsize=(8,6))
# corr = returns.corr()

# plt.imshow(corr.values, interpolation='nearest', aspect='auto')
# plt.colorbar(label='Correlation')
# plt.title('Correlation matrix (100 tickers)')
# plt.xlabel('Tickers')
# plt.ylabel('Tickers')
# plt.tight_layout()
# plt.show()

# # Funzioni di supporto
# n = n_tickers
# bounds = tuple((0.0, 1.0) for _ in range(n))
# cons = ({'type':'eq', 'fun': lambda w: np.sum(w) - 1})

# def port_stats(weights, mean_returns, cov_matrix):
#     ret = np.dot(weights, mean_returns)
#     vol = np.sqrt(np.dot(weights, cov_matrix.dot(weights)))
#     return ret, vol

# def min_vol(weights, mean_returns, cov_matrix):
#     return port_stats(weights, mean_returns, cov_matrix)[1]

# target_returns = np.linspace(mean_ann.min()*0.6, mean_ann.max()*1.4, 30)
# frontier_vol = []
# frontier_ret = []

# w0 = np.repeat(1/n, n)

# for targ in target_returns:
#     cons_t = (
#         cons,
#         {'type':'eq', 'fun': lambda w, targ=targ: np.dot(w, mean_ann) - targ}
#     )
#     res = minimize(min_vol, w0, args=(mean_ann.values, cov_ann.values),
#                    method='SLSQP', bounds=bounds, constraints=cons_t,
#                    options={'maxiter':200, 'ftol':1e-6})
#     if not res.success:
#         res = minimize(min_vol, w0, args=(mean_ann.values, cov_ann.values),
#                        method='SLSQP', bounds=bounds, constraints=cons)
#     w_opt = res.x
#     r_opt, v_opt = port_stats(w_opt, mean_ann.values, cov_ann.values)
#     frontier_ret.append(r_opt)
#     frontier_vol.append(v_opt)
#     w0 = w_opt  # warm start

# frontier_ret = np.array(frontier_ret)
# frontier_vol = np.array(frontier_vol)

# # Plot frontier: rischi (x) vs rendimento (y)
# plt.figure(figsize=(8,5))
# plt.plot(frontier_vol, frontier_ret, '-o', markersize=4, alpha=0.8)
# plt.xlabel('Annualized Volatility')
# plt.ylabel('Annualized Return')
# plt.title('Efficient Frontier (Markowitz) - Simulated')
# plt.grid(True)
# plt.tight_layout()
# plt.show()

# # Scatter dei rendimenti aspettati vs volatilità dei singoli titoli
# single_vol = returns.std() * np.sqrt(trading_days)
# single_ret = mean_ann
# plt.figure(figsize=(8,5))
# plt.scatter(single_vol, single_ret, s=10, alpha=0.6)
# plt.xlabel('Volatility (ann)')
# plt.ylabel('Return (ann)')
# plt.title('Single assets: Return vs Volatility')
# plt.tight_layout()
# plt.show()

# # Heatmap delle correlazioni con etichette raggruppate
# # Visualizzare una versione "clamped" per evidenziare valori estremi
# plt.figure(figsize=(10,8))
# plt.matshow(corr.values, fignum=1)
# plt.colorbar()
# plt.title('Correlation heatmap (matshow)')
# plt.show()

# # Analisi memory/performance:
# print("Cov matrix shape:", cov_ann.shape)
# print("Cov matrix memory (MB):", cov_ann.values.nbytes/(1024**2))
