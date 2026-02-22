# # Esercizio 1 — Creare un grafico OHLC per un titolo a scelta, utilizzando dati storici scaricati da una fonte pubblica.
# import yfinance as yf
# import pandas as pd
# import mplfinance as mpf

# ticker = "AAPL"
# df = yf.download(ticker, period="1y", interval="1d", auto_adjust=False)

# if isinstance(df.columns, pd.MultiIndex):
#     df.columns = df.columns.get_level_values(0)

# df.columns = [str(c).capitalize().strip() for c in df.columns]

# needed_cols = ['Open', 'High', 'Low', 'Close', 'Volume']
# df = df[[c for c in needed_cols if c in df.columns]].dropna()

# for col in df.columns:
#     df[col] = pd.to_numeric(df[col], errors='coerce')
# df = df.dropna()

# df['SMA10'] = df['Close'].rolling(10).mean()
# df['SMA50'] = df['Close'].rolling(50).mean()

# sma10 = mpf.make_addplot(df['SMA10'], color='blue')
# sma50 = mpf.make_addplot(df['SMA50'], color='orange')

# style = mpf.make_mpf_style(base_mpf_style='yahoo', rc={'font.size': 9})

# mpf.plot(
#     df,
#     type='candle',
#     style=style,
#     addplot=[sma10, sma50],
#     volume=True,
#     title=f"{ticker} — OHLC (ultimo anno)",
#     ylabel='Prezzo (USD)',
#     tight_layout=True,
#     savefig='ohlc_example.png'
# )
# print("OHLC grafico creato e salvato come 'ohlc_example.png'.")

# #Esercizio 2 — Applicare indicatori tecnici (media mobile, RSI o MACD) a una serie di prezzi simulata e rappresentarli graficamente.

# import numpy as np
# import pandas as pd
# import matplotlib.pyplot as plt

# np.random.seed(42)
# n = 1000
# dt = 1/252
# mu = 0.10
# sigma = 0.25
# S0 = 100

# eps = np.random.normal(0, 1, n)
# logret = (mu - 0.5 * sigma**2)*dt + sigma*np.sqrt(dt)*eps
# price = S0 * np.exp(np.cumsum(logret))

# dates = pd.date_range(end=pd.Timestamp.today(), periods=n)
# df = pd.DataFrame({'Close': price}, index=dates)

# df['SMA_20'] = df['Close'].rolling(20).mean()
# df['EMA_20'] = df['Close'].ewm(span=20, adjust=False).mean()

# def rsi(series, period=14):
#     delta = series.diff()
#     up = delta.clip(lower=0)
#     down = -1 * delta.clip(upper=0)
#     ma_up = up.rolling(period).mean()
#     ma_down = down.rolling(period).mean()
#     rs = ma_up / ma_down
#     return 100 - (100 / (1 + rs))

# df['RSI_14'] = rsi(df['Close'], 14)

# ema12 = df['Close'].ewm(span=12, adjust=False).mean()
# ema26 = df['Close'].ewm(span=26, adjust=False).mean()
# df['MACD'] = ema12 - ema26
# df['MACD_signal'] = df['MACD'].ewm(span=9, adjust=False).mean()

# # Plot
# fig, axes = plt.subplots(3, 1, figsize=(12, 9), gridspec_kw={'height_ratios':[3,1,1]}, sharex=True)
# axes[0].plot(df.index, df['Close'], label='Close', color='black')
# axes[0].plot(df.index, df['SMA_20'], label='SMA20', color='orange')
# axes[0].plot(df.index, df['EMA_20'], label='EMA20', color='purple')
# axes[0].set_title("Prezzo simulato + SMA/EMA")
# axes[0].legend()

# axes[1].plot(df.index, df['RSI_14'], color='blue')
# axes[1].axhline(70, color='red', linestyle='--', linewidth=0.8)
# axes[1].axhline(30, color='green', linestyle='--', linewidth=0.8)
# axes[1].set_ylabel("RSI (14)")

# axes[2].plot(df.index, df['MACD'], label='MACD', color='black')
# axes[2].plot(df.index, df['MACD_signal'], label='Signal', color='red')
# axes[2].axhline(0, color='gray', linewidth=0.7)
# axes[2].legend()

# plt.tight_layout()
# plt.show()

# #Esercizio 3 — Generare una heatmap di correlazione per almeno 5 asset diversi e commentarne i risultati.

# import pandas as pd
# import numpy as np
# import seaborn as sns
# import matplotlib.pyplot as plt

# np.random.seed(42)
# dates = pd.date_range(start="2025-01-01", periods=252)  # circa 1 anno di trading
# assets = ['Asset A', 'Asset B', 'Asset C', 'Asset D', 'Asset E']

# # Simulo rendimenti giornalieri random con correlazioni controllate
# # Matrice di covarianza arbitraria
# cov_matrix = np.array([
#     [0.0004, 0.0002, 0.0001, 0.0001, 0.00005],
#     [0.0002, 0.0005, 0.0002, 0.0001, 0.0001],
#     [0.0001, 0.0002, 0.0003, 0.00005, 0.00002],
#     [0.0001, 0.0001, 0.00005, 0.0004, 0.00001],
#     [0.00005, 0.0001, 0.00002, 0.00001, 0.0003]
# ])

# # Genero i rendimenti multivariati
# rets = np.random.multivariate_normal(mean=[0,0,0,0,0], cov=cov_matrix, size=len(dates))
# df = pd.DataFrame(rets, index=dates, columns=assets)

# corr = df.corr()

# plt.figure(figsize=(8,6))
# sns.heatmap(corr, annot=True, fmt=".2f", cmap='coolwarm', vmin=-1, vmax=1, linewidths=0.5)
# plt.title("Heatmap Correlazione Dati Sintetici — 5 asset")
# plt.tight_layout()
# plt.show()

# print("Commento di esempio:")
# for col in corr.columns:
#     top = corr[col].drop(col).sort_values(ascending=False).index[0]
#     print(f" - {col} è più correlato con {top} (corr = {corr.loc[col, top]:.2f})")

# print("\nInterpretazione: valori vicini a 1 indicano movimenti molto simili, valori vicino a -1 movimenti opposti. Usa questa matrice per testare strategie di diversificazione senza dati reali.")

# # Esercizio 4- — Simulare un portafoglio con 4 asset e tracciare la frontiera efficiente, evidenziando i portafogli a rischio minimo e massimo rendimento.

# import yfinance as yf
# import numpy as np
# import pandas as pd
# import matplotlib.pyplot as plt

# # Lista di 4 asset
# tickers = ["AAPL", "MSFT", "GOOG", "AMZN"]

# # Scarica i dati
# df = yf.download(tickers, start="2022-01-01", end="2025-10-20", progress=False)

# # Se ha un MultiIndex, prova a prendere 'Adj Close', altrimenti l'ultimo livello disponibile
# if isinstance(df.columns, pd.MultiIndex):
#     if "Adj Close" in df.columns.get_level_values(0):
#         df = df["Adj Close"].copy()
#     else:
#         # Se 'Adj Close' non esiste, prova 'Close'
#         livello = "Close" if "Close" in df.columns.get_level_values(0) else df.columns.levels[0][0]
#         df = df[livello].copy()
# else:
#     # Nessun MultiIndex → tiene solo colonne numeriche
#     possibili = [c for c in df.columns if c in ["Adj Close", "Close"]]
#     if possibili:
#         df = df[possibili]
#     else:
#         df = df.copy()

# # Rimuove colonne con dati mancanti
# df = df.dropna(axis=1, how="any")

# print("Asset utilizzati:", list(df.columns))

# # Calcolo dei rendimenti giornalieri
# returns = df.pct_change().dropna()

# # Statistiche
# mean_returns = returns.mean()
# cov_matrix = returns.cov()

# # Simulazione di 10.000 portafogli casuali
# num_portfolios = 10000
# results = np.zeros((3, num_portfolios))

# for i in range(num_portfolios):
#     weights = np.random.random(len(df.columns))
#     weights /= np.sum(weights)
#     portfolio_return = np.dot(weights, mean_returns)
#     portfolio_volatility = np.sqrt(np.dot(weights.T, np.dot(cov_matrix, weights)))
#     results[0, i] = portfolio_volatility
#     results[1, i] = portfolio_return
#     results[2, i] = portfolio_return / portfolio_volatility  # Sharpe ratio

# # DataFrame risultati
# results_df = pd.DataFrame(results.T, columns=["Volatility", "Return", "Sharpe"])

# # Portafogli chiave
# min_risk = results_df.loc[results_df["Volatility"].idxmin()]
# max_return = results_df.loc[results_df["Return"].idxmax()]
# max_sharpe = results_df.loc[results_df["Sharpe"].idxmax()]

# # Traccia la frontiera efficiente
# plt.figure(figsize=(10, 6))
# plt.scatter(results_df["Volatility"], results_df["Return"], c=results_df["Sharpe"], cmap="viridis", alpha=0.6)
# plt.colorbar(label="Sharpe Ratio")

# # Evidenzia i portafogli speciali
# plt.scatter(min_risk["Volatility"], min_risk["Return"], color="red", s=80, label="Rischio minimo")
# plt.scatter(max_return["Volatility"], max_return["Return"], color="blue", s=80, label="Massimo rendimento")
# plt.scatter(max_sharpe["Volatility"], max_sharpe["Return"], color="green", s=100, label="Sharpe massimo")

# plt.title("Frontiera Efficiente - 4 Asset (AAPL, MSFT, GOOG, AMZN)")
# plt.xlabel("Volatilità (Rischio)")
# plt.ylabel("Rendimento Atteso")
# plt.legend()
# plt.grid(True)
# plt.show()

# # Esercizio 5 — Creare un treemap che rappresenti la composizione di un portafoglio con 6 asset, colorandolo in base alle variazioni di rendimento.

# import yfinance as yf
# import pandas as pd
# import numpy as np
# import matplotlib.pyplot as plt
# import squarify

# tickers = ['AAPL', 'MSFT', 'GOOGL', 'AMZN', 'TSLA', 'NVDA']  # 6 asset di esempio
# end = pd.Timestamp.today()
# start = end - pd.Timedelta(days=90)  # ultimi 3 mesi

# prices = yf.download(
#     tickers,
#     start=start.strftime("%Y-%m-%d"),
#     end=end.strftime("%Y-%m-%d"),
#     progress=False
# )['Close'].dropna()
# # rendimento percentuale su periodo
# perf = prices.iloc[-1] / prices.iloc[0] - 1

# # ipotetico portafoglio (allocazioni)
# alloc = np.array([0.20, 0.15, 0.15, 0.20, 0.15, 0.15])
# alloc = alloc / alloc.sum()

# labels = [f"{t}\n{alloc[i]*100:.0f}%\n{perf[t]*100:.2f}%" for i,t in enumerate(tickers)]
# sizes = alloc * 100 
# # colori: mappa perf dalla rosso (neg) al verde (pos)
# cmap = plt.get_cmap('RdYlGn')
# vmin, vmax = -0.2, 0.2
# norm_perf = np.clip((perf.values - vmin) / (vmax - vmin), 0,1)
# colors = [cmap(val) for val in norm_perf]

# plt.figure(figsize=(10,6))
# squarify.plot(sizes=sizes, label=labels, color=colors, alpha=0.9, text_kwargs={'fontsize':10})
# plt.axis('off')
# plt.title("Treemap Portafoglio (6 asset) — colore = rendimento ultimi 3 mesi")
# plt.show()

# print("Rendimenti ultimi 3 mesi (percentuale):")
# for t in tickers:
#     print(f" - {t}: {perf[t]*100:.2f}%")