# Esercizio 1

# Simula la traiettoria di una mongolfiera che sale lentamente e cambia direzione: usa colore o spessore della linea per indicare velocità.

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection

# Simulazione traiettoria
t = np.linspace(0, 10, 500)
x = np.cumsum(np.cos(t/2))          # direzione x cambia lentamente
y = np.cumsum(np.sin(t/3))          # direzione y cambia più lentamente
z = t*10                            # salita lenta

# Calcolo velocità istantanea
dx = np.gradient(x)
dy = np.gradient(y)
dz = np.gradient(z)
speed = np.sqrt(dx**2 + dy**2 + dz**2)

# Line3D con colorazione secondo velocità
fig = plt.figure(figsize=(10,6))
ax = fig.add_subplot(111, projection='3d')
points = np.array([x, y, z]).T.reshape(-1,1,3)
segments = np.concatenate([points[:-1], points[1:]], axis=1)
lc = LineCollection(segments[:, :, :2], cmap='viridis', norm=plt.Normalize(speed.min(), speed.max()))
lc.set_array(speed)
lc.set_linewidth(2)

ax.plot(x, y, z, color='blue', lw=2)
sc = ax.scatter(x, y, z, c=speed, cmap='viridis', s=20)
fig.colorbar(sc, ax=ax, label="Velocità")
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")
ax.set_title("Traiettoria mongolfiera con velocità")
plt.show()

# Esercizio 2

# Crea uno scatter 3D di punti rappresentanti stazioni meteorologiche, con trasparenza per densità e colore per temperatura.

np.random.seed(42)
n_stations = 200
x = np.random.uniform(0,100, n_stations)
y = np.random.uniform(0,100, n_stations)
z = np.random.uniform(0,50, n_stations)  # altitudine
temperature = np.random.uniform(-10,35, n_stations)

fig = plt.figure(figsize=(10,7))
ax = fig.add_subplot(111, projection='3d')
sc = ax.scatter(x, y, z, c=temperature, cmap='coolwarm', s=50, alpha=0.6)
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Altitudine (m)")
ax.set_title("Stazioni meteorologiche - temperatura e densità")
fig.colorbar(sc, ax=ax, label="Temperatura (°C)")
plt.show()

# Esercizio 3

# Visualizza la superficie di una collina o un cratere usando plot_surface e confrontala con un wireframe: commenta differenze e leggibilità. Personalizza viste con angoli diversi, aggiungi colorbar e trasparenze.

from mpl_toolkits.mplot3d import Axes3D

# Griglia
X = np.linspace(-5,5,100)
Y = np.linspace(-5,5,100)
X, Y = np.meshgrid(X,Y)
Z = np.exp(-0.1*(X**2 + Y**2))*50  # forma collina

fig = plt.figure(figsize=(12,6))

# plot_surface
ax1 = fig.add_subplot(121, projection='3d')
surf = ax1.plot_surface(X,Y,Z, cmap='terrain', alpha=0.9)
ax1.set_title("Surface plot")
fig.colorbar(surf, ax=ax1, shrink=0.5, aspect=10)
ax1.view_init(elev=30, azim=45)

# wireframe
ax2 = fig.add_subplot(122, projection='3d')
wire = ax2.plot_wireframe(X,Y,Z, color='brown', linewidth=1)
ax2.set_title("Wireframe plot")
ax2.view_init(elev=30, azim=45)

plt.tight_layout()
plt.show()

print("Analisi:")
print("Il plot_surface evidenzia meglio il volume e la colorazione della collina, mentre il wireframe mostra solo la struttura geometrica.")
print("L'uso di alpha e colorbar aiuta a percepire profondità e variazioni di altezza in scenari complessi.")