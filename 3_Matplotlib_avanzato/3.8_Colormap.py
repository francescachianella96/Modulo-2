#Esempio 1
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap

data = np.random.rand(6,6)

colors = ["blue", "white", "red"]
custom_cmap = LinearSegmentedColormap.from_list("blue_white_red", colors)

plt.matshow(data, cmap=custom_cmap)
plt.colorbar()
plt.title("Heatmap con colormap personalizzata")
plt.show()

#Esempio 2
from matplotlib import colors

data = np.random.rand(6,6) * 1000
plt.matshow(data, cmap="viridis", norm=colors.LogNorm())
plt.colorbar()
plt.title("Heatmap con normalizzazione logaritmica")
plt.show()

#Esempio 3
from matplotlib.colors import ListedColormap

data = np.random.randint(0, 5, (6,6))
discrete_cmap = ListedColormap(["red", "green", "blue", "yellow", "purple"])

plt.matshow(data, cmap=discrete_cmap)
plt.colorbar(ticks=range(5))
plt.title("Heatmap con colormap discreta")
plt.show()