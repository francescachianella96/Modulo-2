# # Esercizio 1

# # Crea una heatmap 10x10 di valori casuali usando una colormap diverging, evidenziando valori negativi e positivi.

# import numpy as np
# import matplotlib.pyplot as plt
# import seaborn as sns

# np.random.seed(42)
# data = np.random.randn(10,10)  # valori negativi e positivi

# plt.figure(figsize=(8,6))
# sns.heatmap(data, cmap='coolwarm', center=0, annot=True)
# plt.title("Heatmap 10x10 - valori negativi e positivi")
# plt.show()

# # Esercizio 2

# # Applica normalizzazione logaritmica a un dataset con valori da 1 a 10000 e rappresentalo con una colormap continua.

# from matplotlib.colors import LogNorm

# data_log = np.random.randint(1, 10001, size=(10,10))

# plt.figure(figsize=(8,6))
# plt.imshow(data_log, cmap='viridis', norm=LogNorm())
# plt.colorbar(label="Valori (log scale)")
# plt.title("Heatmap con normalizzazione logaritmica")
# plt.show()

# # Esercizio 3

# # Genera una heatmap discreta per 6 categorie di prodotto e aggiungi una colorbar personalizzata con etichette testuali.

# categories = np.random.randint(0,6,size=(10,10))
# cmap = plt.get_cmap('tab10', 6)

# plt.figure(figsize=(8,6))
# im = plt.imshow(categories, cmap=cmap, vmin=0, vmax=5)
# cbar = plt.colorbar(im, ticks=np.arange(0,6))
# cbar.ax.set_yticklabels([f"Categoria {i}" for i in range(6)])
# plt.title("Heatmap discreta - categorie prodotto")
# plt.show()

# # Esercizio 4

# # Prova inversione e shifting di colormap su dati meteorologici (temperature) per evidenziare minimi e massimi.

# np.random.seed(42)
# temperature = np.random.uniform(-10,35,(10,10))

# # Colormap invertita
# plt.figure(figsize=(8,6))
# plt.imshow(temperature, cmap='coolwarm_r')  # colormap invertita
# plt.colorbar(label="Temperatura (°C)")
# plt.title("Heatmap temperature - colormap invertita")
# plt.show()

# # Colormap shift: usando TwoSlopeNorm per evidenziare valori intorno a 15°C
# from matplotlib.colors import TwoSlopeNorm
# norm = TwoSlopeNorm(vmin=temperature.min(), vcenter=15, vmax=temperature.max())

# plt.figure(figsize=(8,6))
# plt.imshow(temperature, cmap='coolwarm', norm=norm)
# plt.colorbar(label="Temperatura (°C)")
# plt.title("Heatmap temperature - colormap shift attorno a 15°C")
# plt.show()