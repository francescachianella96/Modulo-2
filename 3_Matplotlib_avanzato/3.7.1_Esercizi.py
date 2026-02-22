# Esercizio 1

# Visualizza una matrice 10x10 di vendite mensili per prodotto: aggiungi annotazioni dinamiche e marker automatici per valori > 90.

import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)
sales = np.random.randint(50, 100, size=(10,10))

fig, ax = plt.subplots(figsize=(8,6))
cax = ax.matshow(sales, cmap='YlGnBu')

# Annotazioni dinamiche
for i in range(sales.shape[0]):
    for j in range(sales.shape[1]):
        ax.text(j, i, str(sales[i,j]), va='center', ha='center', color='black')

# Marker automatici per valori > 90
rows, cols = np.where(sales>90)
ax.scatter(cols, rows, s=200, facecolors='none', edgecolors='red', linewidths=2)

plt.colorbar(cax, label="Vendite")
ax.set_title("Matrice vendite mensili con valori critici evidenziati")
plt.show()

# Esercizio 2

# Crea una heatmap della correlazione tra 5 variabili casuali: usa testi automatici per mostrare i valori di correlazione.

import pandas as pd
import seaborn as sns

np.random.seed(42)
df = pd.DataFrame(np.random.randn(100,5), columns=["A","B","C","D","E"])
corr = df.corr()

plt.figure(figsize=(8,6))
sns.heatmap(corr, annot=True, cmap='coolwarm', fmt=".2f")
plt.title("Heatmap della correlazione tra variabili")
plt.show()

# Esercizio 3

# Genera una heatmap interattiva di dati meteorologici (temperature giornaliere per 7 giorni e 7 città), in cui al passaggio del mouse compaiono dettagli aggiuntivi.

# import plotly.express as px
# import pandas as pd
# import numpy as np

# np.random.seed(42)
# cities = [f"Città {i}" for i in range(1,8)]
# days = [f"Giorno {i}" for i in range(1,8)]
# temperatures = np.random.uniform(10,35,size=(7,7))

# df_temp = pd.DataFrame(temperatures, index=cities, columns=days)
# df_melt = df_temp.reset_index().melt(id_vars="index", var_name="Giorno", value_name="Temperatura")
# df_melt.rename(columns={"index":"Città"}, inplace=True)

# fig = px.imshow(df_temp, 
#                 labels=dict(x="Giorno", y="Città", color="Temperatura"),
#                 x=days, y=cities, color_continuous_scale="Viridis", text_auto=True)
# fig.update_traces(text=df_temp.values)
# fig.update_layout(title="Heatmap interattiva delle temperature")
# fig.show()

# # Esercizio 4

# # Combina annotazioni dinamiche e marker automatici per evidenziare simultaneamente valori critici e valori estremi.

# fig, ax = plt.subplots(figsize=(8,6))
# cax = ax.matshow(sales, cmap='YlOrRd')

# # Annotazioni dinamiche
# for i in range(sales.shape[0]):
#     for j in range(sales.shape[1]):
#         ax.text(j, i, str(sales[i,j]), va='center', ha='center', color='black')

# # Marker automatici: rosso se >90, blu se <60
# rows_high, cols_high = np.where(sales>90)
# rows_low, cols_low = np.where(sales<60)
# ax.scatter(cols_high, rows_high, s=200, facecolors='none', edgecolors='red', linewidths=2, label=">90")
# ax.scatter(cols_low, rows_low, s=200, facecolors='none', edgecolors='blue', linewidths=2, label="<60")

# plt.colorbar(cax, label="Vendite")
# ax.set_title("Matrice vendite con evidenziazione valori critici ed estremi")
# ax.legend(loc='upper right')
# plt.show()