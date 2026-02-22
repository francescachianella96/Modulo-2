# #Esempio 1
# import matplotlib.pyplot as plt
# import pandas as pd
# import mplfinance as mpf

# # Dati di esempio (OHLCV)
# data = {
#     "Open": [100, 102, 101, 103, 104],
#     "High": [103, 105, 104, 106, 107],
#     "Low": [99, 101, 100, 102, 103],
#     "Close": [102, 101, 103, 105, 106],
#     "Volume": [1500, 1800, 1700, 2000, 2200]
# }
# df = pd.DataFrame(data, index=pd.date_range("2023-01-01", periods=5))

# # Grafico candlestick con volumi
# mpf.plot(df, type="candle", volume=True, title="Candlestick con volumi")

# #Esempio 2
# import matplotlib.pyplot as plt
# import seaborn as sns
# import numpy as np
# import pandas as pd

# # Simuliamo rendimenti di 4 asset
# np.random.seed(0)
# data = np.random.randn(100, 4)
# df = pd.DataFrame(data, columns=["Asset A", "Asset B", "Asset C", "Asset D"])

# # Calcolo correlazioni
# corr = df.corr()

# # Heatmap
# plt.figure(figsize=(6,4))
# sns.heatmap(corr, annot=True, cmap="coolwarm", center=0)
# plt.title("Heatmap di correlazione")
# plt.show()

# #Esempio 3
# import numpy as np
# import matplotlib.pyplot as plt

# # Rendimenti attesi e covarianza simulati
# np.random.seed(42)
# returns = np.array([0.1, 0.12, 0.14])
# cov_matrix = np.array([[0.005, 0.002, 0.001],
#                        [0.002, 0.006, 0.002],
#                        [0.001, 0.002, 0.007]])

# weights = []
# risks = []
# rets = []

# # Genero portafogli casuali
# for _ in range(5000):
#     w = np.random.rand(3)
#     w /= np.sum(w)
#     weights.append(w)
#     ret = np.dot(w, returns)
#     risk = np.sqrt(np.dot(w.T, np.dot(cov_matrix, w)))
#     risks.append(risk)
#     rets.append(ret)

# # Plot
# plt.scatter(risks, rets, c=rets, cmap="viridis", alpha=0.5)
# plt.xlabel("Rischio (Deviazione Standard)")
# plt.ylabel("Rendimento Atteso")
# plt.title("Frontiera Efficiente (simulazione)")
# plt.colorbar(label="Rendimento")
# plt.show()