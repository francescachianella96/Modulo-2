#Esempio 1 - KDE univariata con seaborn
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# concatenazione di una serie di dati da distribuzione normale
x = np.concatenate([np.random.normal(-2, 0.5, 300),
                    np.random.normal(1.5, 0.8, 500),
                    np.random.normal(4, 0.4, 200)])

plt.figure(figsize=(8,4))

# creazione di istogramma 
# con bins decidiamo l'intervallo di dati da mostrare
# con stat="density" facciamo sì che l'area sottostante al grafico sia 1
sns.histplot(x, bins=40, stat="density", alpha=0.3, label="Istogramma")
# con kdeplot creiamo un grafico KDE con una distribuzione liscia dei dati
# con bw_method="scott" gli diciamo come calcolare direttamente la bandwidth. 
# scott è uno dei metodi standard default.  
sns.kdeplot(x, bw_method="scott", label="KDE (Scott)")
# creiamo un'altra distribuzione, per confrontarla con la prima 
# con bw_adjust=0.5 dimezza la larghezza della banda, rendendo la curva più dettagliata
# questa curva sarà anche più rumorosa, anche se è più fedele ai dati
sns.kdeplot(x, bw_adjust=0.5, linestyle="--", label="KDE (bw x0.5)")
plt.legend()
plt.title("Distribuzione con KDE univariata")
plt.show()

#Esempio 2 - KDE bidimensionale

x = np.random.normal(loc=0, scale=1, size=1000)
y = 0.5*x + np.random.normal(scale=0.8, size=1000)

plt.figure(figsize=(6,6))
# curva KDE con le due dimensioni, x e y
# con fill=True riempiamo le aree tra le curve di livello
# con thresh=0.05 impostiamo una densità al di sotto della quale i punti non vengono considerati e
# con levels=8 disegnamo 8 livelli per indicare diverse altezze delle densità
sns.kdeplot(x=x, y=y, fill=True, cmap="mako", thresh=0.05, levels=8)
# creiamo uno scatter plot che prende un punto ogni 50
plt.scatter(x[::50], y[::50], s=10, alpha=0.4, label="Campione (sottocamp.)")
plt.title("KDE bidimensionale (contour + fill)")
plt.xlabel("X"); plt.ylabel("Y"); plt.legend()
plt.show()

# Esempio 3 - KDE condizionato

tips = sns.load_dataset("tips")

plt.figure(figsize=(8,4))
# creazione di KDE condizionato per time (luch/dinner)
# con common_norm=False andiamo a normalizzare separatamente le due curve
sns.kdeplot(data=tips, x="total_bill", hue="time", common_norm=False, fill=False)
plt.title("KDE di total_bill condizionate a 'time' (Lunch/Dinner)")
plt.show()

# Esempio 4 - Ricerca migliore bandwidth
from sklearn.model_selection import GridSearchCV
from sklearn.neighbors import KernelDensity

x = np.concatenate([np.random.normal(0,1,300), np.random.normal(5,0.5,200)])[:, None]

# creazione di parametri per la bandwitdth da testare
params = {'bandwidth': np.logspace(-1,1,20)}
# creazione grid con GridSearchCV andiamo a ricercare in automatico la griglia migliore
# con KernelDensity(kernel='gaussian') stimamo unsando la distribuzione gaussiana
# e infine gli andiamo a passare la variabile params con le bandwidth da testare
# quindi GridSearch andrà a valutare i vari modelli di bandwith e vedrà quale si adatta meglio ai dati
grid = GridSearchCV(KernelDensity(kernel='gaussian'), params)
# allenamento del modello
grid.fit(x)
# scelta del modello migliore
best_bw = grid.best_estimator_.bandwidth
print("Miglior bandwidth (CV):", best_bw)

# creazione di variabile KDE con bandwidth ottimizzata 
kde = KernelDensity(bandwidth=best_bw).fit(x)
X_plot = np.linspace(x.min()-1, x.max()+1, 500)[:, None]
log_dens = kde.score_samples(X_plot)
plt.figure(figsize=(8,4))
plt.fill_between(X_plot[:,0], np.exp(log_dens), alpha=0.6)
plt.title("KDE con bandwidth ottimizzato (CV)")
plt.show()

# Esempio 5 - Stima KDE bidimensionale 3D

from mpl_toolkits.mplot3d import Axes3D
from scipy.stats import gaussian_kde

x = np.random.normal(size=1000)
y = 0.8*x + np.random.normal(scale=0.7,size=1000)

# con v stack impiliamo gli array in verticale, così che diventino una matrice
xy = np.vstack([x,y])
# creazione variabile kde che crea una distribuzione gaussiana della matrice xy
# determinando automaticamente con la regola di scott (default) la bandwidth ottimale
kde = gaussian_kde(xy)

# andiamo a creare 100 punti equidistanti tra x ed y
xi, yi = np.mgrid[x.min():x.max():100j, y.min():y.max():100j]
# andiamo a creare le coordinate della griglia per stimare la densità
coords = np.vstack([xi.ravel(), yi.ravel()])
# zi conterrà la densità stimata per ogni punto della griglia
zi = kde(coords).reshape(xi.shape)

fig = plt.figure(figsize=(8,6))
ax = fig.add_subplot(111, projection='3d')
ax.plot_surface(xi, yi, zi, cmap='viridis', linewidth=0, antialiased=True, alpha=0.8)
ax.set_title("KDE 3D (superficie)")
ax.set_xlabel("X"); ax.set_ylabel("Y"); ax.set_zlabel("Density")
plt.show()