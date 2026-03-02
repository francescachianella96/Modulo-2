# Esercizio 1
# Creare uno scatter geografico colorato in base a una variabile numerica e aggiungere una legenda esplicativa.

import pandas as pd
import matplotlib.pyplot as plt
# import geopandas as gpd

# Simuliamo un dataset con latitudine, longitudine e valore numerico
data = pd.DataFrame({
    'lat': [40.7, 40.75, 40.8, 40.72, 40.78],
    'lon': [-74, -73.95, -73.98, -74.02, -73.99],
    'value': [10, 20, 15, 30, 25]
})

plt.figure(figsize=(8,6))
sc = plt.scatter(data['lon'], data['lat'], c=data['value'], cmap='viridis', s=100)
plt.colorbar(sc, label='Valore numerico')
plt.xlabel('Longitudine')
plt.ylabel('Latitudine')
plt.title('Scatter geografico colorato')
plt.show()


# Esercizio 2
# Costruire una heatmap o KDE per evidenziare le zone a maggiore densità di punti.

import seaborn as sns

plt.figure(figsize=(8,6))
sns.kdeplot(x=data['lon'], y=data['lat'], fill=True, cmap='Reds', thresh=0.05, levels=100)
plt.scatter(data['lon'], data['lat'], c='black', s=50, alpha=0.5)  # punti originali
plt.xlabel('Longitudine')
plt.ylabel('Latitudine')
plt.title('KDE geospaziale delle densità')
plt.show()


# Esercizio 3
# Caricare uno shapefile con Geopandas e rappresentare una variabile tematica tramite gradiente di colore.
# Discutere i pattern osservati, identificando concentrazioni e relazioni spaziali tra variabili.

# Esempio: shapefile di boroughs di New York (puoi scaricarlo da internet)
# url_shapefile = "https://data.cityofnewyork.us/api/geospatial/7t3b-ywvw?method=export&format=Shapefile"
# boroughs = gpd.read_file("NYC_Boroughs.shp")

# # Per esempio generiamo un GeoDataFrame sintetico
# from shapely.geometry import Polygon

# boroughs = gpd.GeoDataFrame({
#     'name': ['A', 'B', 'C'],
#     'value': [50, 30, 70],
#     'geometry': [
#         Polygon([(-74,40.7),(-73.95,40.7),(-73.95,40.75),(-74,40.75)]),
#         Polygon([(-73.95,40.7),(-73.9,40.7),(-73.9,40.75),(-73.95,40.75)]),
#         Polygon([(-74,40.75),(-73.95,40.75),(-73.95,40.8),(-74,40.8)])
#     ]
# })

# boroughs.plot(column='value', cmap='coolwarm', legend=True, edgecolor='black')
# plt.title('Mappa tematica con gradiente di colore')
# plt.show()