# Esercizio 1
# Creare un grafico lmplot che mostri la regressione lineare tra due variabili numeriche, regolando intervallo di confidenza e dimensione dei punti.


import seaborn as sns
import matplotlib.pyplot as plt

sns.set_theme(style="whitegrid")
tips = sns.load_dataset("tips")

# lmplot con regressione lineare, intervallo di confidenza e dimensione punti
sns.lmplot(
    data=tips,
    x="total_bill",
    y="tip",
    ci=95,          # intervallo di confidenza 95%
    scatter_kws={"s": 50, "alpha":0.7},  # dimensione punti e trasparenza
    line_kws={"color": "red", "linewidth": 2}
)
plt.title("Regressione lineare tra total_bill e tip")
plt.show()

# Esercizio 2
# Estendere il grafico introducendo una variabile categoriale con hue, confrontando più gruppi.

sns.lmplot(
    data=tips,
    x="total_bill",
    y="tip",
    hue="sex",          # confronto tra maschi e femmine
    ci=95,
    scatter_kws={"s": 50, "alpha":0.6},
    palette="Set1",
    markers=["o", "s"],
    line_kws={"linewidth":2}
)
plt.title("Regressione lineare totale vs tip per sesso")
plt.show()

# Esercizio 3
# Utilizzare col e row per generare una griglia di regressioni e interpretare le differenze tra i sottogruppi.

sns.lmplot(
    data=tips,
    x="total_bill",
    y="tip",
    hue="sex",
    col="time",         # griglia per colonna (Lunch/Dinner)
    row="smoker",       # griglia per riga (Yes/No)
    ci=95,
    palette="Set2",
    scatter_kws={"s": 40, "alpha":0.6},
    height=4,
    aspect=1
)
plt.subplots_adjust(top=0.9)
plt.suptitle("Griglia di regressioni per smoker e time, differenziando sesso")
plt.show()

# Esercizio 4
# Visualizzare una regressione multivariata continua in 3D, scegliendo colori e angolazioni appropriate.

from mpl_toolkits.mplot3d import Axes3D
from sklearn.linear_model import LinearRegression
import numpy as np

# Variabili indipendenti: total_bill e size
X = tips[['total_bill','size']].values
y = tips['tip'].values

# Modello lineare 3D
model = LinearRegression()
model.fit(X, y)

# Creazione griglia per superficie
x_surf, y_surf = np.meshgrid(
    np.linspace(X[:,0].min(), X[:,0].max(), 20),
    np.linspace(X[:,1].min(), X[:,1].max(), 20)
)
z_surf = model.predict(np.c_[x_surf.ravel(), y_surf.ravel()]).reshape(x_surf.shape)

# Plot 3D
fig = plt.figure(figsize=(10,7))
ax = fig.add_subplot(111, projection='3d')
ax.scatter(X[:,0], X[:,1], y, c='blue', s=40, alpha=0.6, label='Dati reali')
ax.plot_surface(x_surf, y_surf, z_surf, color='orange', alpha=0.5)
ax.set_xlabel("Total Bill")
ax.set_ylabel("Size")
ax.set_zlabel("Tip")
ax.view_init(elev=25, azim=135)  # angolazione per migliore visualizzazione
plt.title("Regressione lineare multivariata 3D: tip ~ total_bill + size")
plt.show()