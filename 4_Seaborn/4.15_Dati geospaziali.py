#Esempio 1
import matplotlib.pyplot as plt
import numpy as np

np.random.seed(0)
lat = np.random.uniform(35, 47, 300)   # latitudine Italia
lon = np.random.uniform(6, 18, 300)    # longitudine Italia
valori = np.random.normal(100, 20, 300)

plt.figure(figsize=(7,6))
sc = plt.scatter(lon, lat, c=valori, cmap="viridis", s=50, alpha=0.7, edgecolors="k")
plt.colorbar(sc, label="Valore misurato")
plt.title("Distribuzione geografica multivariata (simulata)")
plt.xlabel("Longitudine")
plt.ylabel("Latitudine")
plt.show()

#Esempio 2
import seaborn as sns
import pandas as pd

df = pd.DataFrame({"lon": lon, "lat": lat, "valore": valori})

plt.figure(figsize=(7,6))
sns.kdeplot(data=df, x="lon", y="lat", fill=True, cmap="mako", levels=50, alpha=0.8)
sns.scatterplot(data=df, x="lon", y="lat", s=10, color="white", alpha=0.3)
plt.title("KDE spaziale delle distribuzioni geografiche")
plt.xlabel("Longitudine")
plt.ylabel("Latitudine")
plt.show()

# #Esempio 3
# import geopandas as gpd
# import matplotlib.pyplot as plt

# world = gpd.read_file(gpd.datasets.get_path("naturalearth_lowres"))
# world["density"] = world["pop_est"] / world["area"]

# world.plot(column="density", cmap="YlOrRd", legend=True, edgecolor="black")
# plt.title("Distribuzione della densità di popolazione per paese")
# plt.show()