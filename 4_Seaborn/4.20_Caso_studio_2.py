# #Esempio 1

# import yfinance as yf
# import matplotlib.pyplot as plt

# tesla = yf.Ticker("TSLA")
# tesla_data = tesla.history(period="2y")

# plt.figure(figsize=(12,5))
# plt.plot(tesla_data.index, tesla_data['Close'], color='blue', label='Prezzo di chiusura')
# plt.title("Andamento prezzo di chiusura TSLA - ultimi 2 anni")
# plt.xlabel("Data")
# plt.ylabel("Prezzo ($)")
# plt.legend()
# plt.show()


# #Esempio 2

# fig, ax1 = plt.subplots(figsize=(12,5))

# ax1.plot(tesla_data.index, tesla_data['Close'], color='blue', label='Prezzo di chiusura')
# ax1.set_xlabel("Data")
# ax1.set_ylabel("Prezzo ($)")
# ax1.legend(loc='upper left')

# ax2 = ax1.twinx()
# ax2.bar(tesla_data.index, tesla_data['Volume'], color='orange', alpha=0.3, label='Volume')
# ax2.set_ylabel("Volume")
# ax2.legend(loc='upper right')

# plt.title("Prezzo di chiusura e volumi TSLA")
# plt.show()


# #Esempio 3

# plt.figure(figsize=(10,5))
# plt.scatter(tesla_data['Close'], tesla_data['Volume'], color='purple', alpha=0.5)
# plt.xlabel("Prezzo di chiusura ($)")
# plt.ylabel("Volume")
# plt.title("Scatter prezzo vs volume TSLA")
# plt.show()


# #Esempio 4

# tesla_data['MA20'] = tesla_data['Close'].rolling(window=20).mean()
# tesla_data['MA50'] = tesla_data['Close'].rolling(window=50).mean()

# plt.figure(figsize=(12,5))
# plt.plot(tesla_data.index, tesla_data['Close'], color='blue', label='Prezzo di chiusura')
# plt.plot(tesla_data.index, tesla_data['MA20'], color='red', label='MA 20 giorni')
# plt.plot(tesla_data.index, tesla_data['MA50'], color='green', label='MA 50 giorni')
# plt.title("Prezzo di chiusura con medie mobili TSLA")
# plt.xlabel("Data")
# plt.ylabel("Prezzo ($)")
# plt.legend()
# plt.show()


# #Esempio 5

# fig, axs = plt.subplots(3, 1, figsize=(12,12), sharex=True)

# # Lineplot prezzo
# axs[0].plot(tesla_data.index, tesla_data['Close'], color='blue')
# axs[0].set_ylabel("Prezzo ($)")
# axs[0].set_title("Prezzo di chiusura TSLA")

# # Volumi
# axs[1].bar(tesla_data.index, tesla_data['Volume'], color='orange', alpha=0.3)
# axs[1].set_ylabel("Volume")

# # Medie mobili
# axs[2].plot(tesla_data.index, tesla_data['MA20'], color='red', label='MA20')
# axs[2].plot(tesla_data.index, tesla_data['MA50'], color='green', label='MA50')
# axs[2].set_ylabel("Prezzo ($)")
# axs[2].set_title("Medie mobili TSLA")
# axs[2].legend()

# plt.xlabel("Data")
# plt.tight_layout()
# plt.show()

# #Esercizio 1

# import pandas as pd
# import matplotlib.pyplot as plt
# import numpy as np

# # Simuliamo un dataset
# np.random.seed(0)
# date = pd.date_range(start='2025-01-01', periods=50)
# price = np.random.normal(100, 5, size=len(date))
# volume = np.random.randint(1000, 5000, size=len(date))

# df = pd.DataFrame({'Date': date, 'Price': price, 'Volume': volume})

# # Creiamo la figura e due subplot
# fig, axs = plt.subplots(2, 1, figsize=(14, 10))
# ax1 = axs[0]
# color_price = 'tab:blue'
# color_volume = 'tab:orange'

# # Lineplot prezzo
# ax1.plot(df['Date'], df['Price'], color=color_price, label='Prezzo', linewidth=2)
# # Scatter prezzo
# ax1.scatter(df['Date'], df['Price'], color='tab:green', label='Prezzo (scatter)', s=50)
# ax1.set_ylabel('Prezzo', color=color_price)
# ax1.tick_params(axis='y', labelcolor=color_price)

# # Creiamo un secondo asse y per il volume
# ax2 = ax1.twinx()
# ax2.bar(df['Date'], df['Volume'], color=color_volume, alpha=0.3, label='Volume')
# ax2.set_ylabel('Volume', color=color_volume)
# ax2.tick_params(axis='y', labelcolor=color_volume)

# # Legenda combinata
# lines, labels = ax1.get_legend_handles_labels()
# bars, bar_labels = ax2.get_legend_handles_labels()
# ax1.legend(lines + bars, labels + bar_labels, loc='upper left')

# ax1.set_title('Prezzo e Volume con Line + Scatter')

# ax3 = axs[1]
# scatter = ax3.scatter(df['Volume'], df['Price'], c=df['Price'], cmap='viridis', s=60, label='Prezzo vs Volume')
# ax3.set_xlabel('Volume')
# ax3.set_ylabel('Prezzo')
# ax3.set_title('Scatter Prezzo vs Volume con Barre di Volume')

# # Barre volume come trasparenza dietro scatter
# ax3.bar(df['Volume'], df['Price'], color='grey', alpha=0.2, label='Volume (bar)')

# # Legenda
# ax3.legend()
# plt.tight_layout()
# plt.show()

# #Esercizio 2

# import pandas as pd
# import matplotlib.pyplot as plt
# import numpy as np

# date_range = pd.date_range(start='2025-01-01', periods=100, freq='D')
# np.random.seed(0)
# close_prices = np.cumsum(np.random.randn(100)) + 100  # prezzi casuali intorno a 100

# # Creiamo il DataFrame
# df = pd.DataFrame({'Close': close_prices}, index=date_range)

# df['MA10'] = df['Close'].rolling(window=10).mean()
# df['MA20'] = df['Close'].rolling(window=20).mean()
# df['MA50'] = df['Close'].rolling(window=50).mean()

# golden_cross = (df['MA10'] > df['MA50']) & (df['MA10'].shift(1) <= df['MA50'].shift(1))
# death_cross = (df['MA10'] < df['MA50']) & (df['MA10'].shift(1) >= df['MA50'].shift(1))

# plt.figure(figsize=(14,7))
# plt.plot(df['Close'], label='Chiusura', color='black')
# plt.plot(df['MA10'], label='MA10', color='blue')
# plt.plot(df['MA20'], label='MA20', color='orange')
# plt.plot(df['MA50'], label='MA50', color='green')
# plt.scatter(df.index[golden_cross], df['Close'][golden_cross], marker='^', color='green', s=100, label='Golden Cross')
# plt.scatter(df.index[death_cross], df['Close'][death_cross], marker='v', color='red', s=100, label='Death Cross')
# plt.title('Prezzo di Chiusura con Medie Mobili e Incroci Significativi')
# plt.xlabel('Data')
# plt.ylabel('Prezzo')
# plt.legend()
# plt.grid(True)
# plt.show()

# #Esercizio 3

# import pandas as pd
# import numpy as np
# import matplotlib.pyplot as plt

# date_rng = pd.date_range(start='2025-01-01', end='2025-03-31', freq='D')
# np.random.seed(42)

# price = np.cumsum(np.random.randn(len(date_rng)) * 2 + 100)  # trend leggero + rumore
# volume = np.random.randint(1000, 5000, size=len(date_rng))

# df = pd.DataFrame({'Date': date_rng, 'Close': price, 'Volume': volume})
# df['Date'] = pd.to_datetime(df['Date'])
# df.set_index('Date', inplace=True)

# weekly = df.resample('W').agg({'Volume':'sum', 'Close':'mean'})

# fig, ax1 = plt.subplots(figsize=(12,6))

# # Istogramma dei volumi settimanali
# ax1.bar(weekly.index, weekly['Volume'], color='skyblue', alpha=0.6, label='Volume settimanale')
# ax1.set_ylabel('Volume', color='blue')
# ax1.tick_params(axis='y', labelcolor='blue')

# # Lineplot dei prezzi medi settimanali su secondo asse y
# ax2 = ax1.twinx()
# ax2.plot(weekly.index, weekly['Close'], color='red', marker='o', label='Prezzo medio settimanale')
# ax2.set_ylabel('Prezzo', color='red')
# ax2.tick_params(axis='y', labelcolor='red')

# # Legenda combinata
# lines, labels = ax1.get_legend_handles_labels()
# lines2, labels2 = ax2.get_legend_handles_labels()
# ax1.legend(lines + lines2, labels + labels2, loc='upper left')

# plt.title('Volume settimanale e prezzo medio settimanale')
# plt.show()

# #Esercizio 4

# import pandas as pd
# import numpy as np
# import matplotlib.pyplot as plt

# np.random.seed(0)
# date = pd.date_range(start='2025-01-01', periods=50)
# price = np.random.normal(100, 5, size=len(date))
# volume = np.random.randint(1000, 5000, size=len(date))

# df = pd.DataFrame({'Date': date, 'Price': price, 'Volume': volume})

# short_window = 5
# long_window = 20
# df['MA_short'] = df['Price'].rolling(short_window).mean()
# df['MA_long'] = df['Price'].rolling(long_window).mean()

# df['Signal'] = 0
# df.loc[df['MA_short'] > df['MA_long'], 'Signal'] = 1  # trend rialzista
# df.loc[df['MA_short'] < df['MA_long'], 'Signal'] = -1 # trend ribassista

# cross_up = df[(df['Signal'] == 1) & (df['Signal'].shift(1) != 1)]
# cross_down = df[(df['Signal'] == -1) & (df['Signal'].shift(1) != -1)]

# price_mean = df['Price'].mean()
# price_std = df['Price'].std()
# volume_mean = df['Volume'].mean()

# anomalies = df[(df['Price'] > price_mean + 2*price_std) & (df['Volume'] < volume_mean)]

# fig, ax1 = plt.subplots(figsize=(14, 7))
# color_price = 'tab:blue'
# color_volume = 'tab:orange'

# # Lineplot prezzo + medie mobili
# ax1.plot(df['Date'], df['Price'], color=color_price, label='Prezzo', linewidth=2)
# ax1.plot(df['Date'], df['MA_short'], color='green', linestyle='--', label=f'MA {short_window} gg')
# ax1.plot(df['Date'], df['MA_long'], color='red', linestyle='--', label=f'MA {long_window} gg')

# # Evidenzia cross medie mobili
# ax1.scatter(cross_up['Date'], cross_up['Price'], color='lime', s=100, label='Cross Up')
# ax1.scatter(cross_down['Date'], cross_down['Price'], color='magenta', s=100, label='Cross Down')

# ax1.set_ylabel('Prezzo', color=color_price)
# ax1.tick_params(axis='y', labelcolor=color_price)

# # Barre volume
# ax2 = ax1.twinx()
# ax2.bar(df['Date'], df['Volume'], color=color_volume, alpha=0.3, label='Volume')
# ax2.set_ylabel('Volume', color=color_volume)
# ax2.tick_params(axis='y', labelcolor=color_volume)

# # Evidenzia anomalie prezzo
# ax1.scatter(anomalies['Date'], anomalies['Price'], color='black', s=120, marker='X', label='Anomalia Prezzo')

# # Legenda combinata
# lines, labels = ax1.get_legend_handles_labels()
# bars, bar_labels = ax2.get_legend_handles_labels()
# ax1.legend(lines + bars, labels + bar_labels, loc='upper left')

# ax1.set_title('Dashboard Prezzo, Volume e Medie Mobili con Pattern e Anomalie')
# plt.tight_layout()
# plt.show()