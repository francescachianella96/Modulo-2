#Esempio 1
import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d import Axes3D

t = np.linspace(0, 50, 200)
x = np.sin(t) * 10
y = np.cos(t) * 10
z = t * 0.5
speed = np.gradient(z)

fig = plt.figure(figsize=(8,6))
ax = fig.add_subplot(111, projection="3d")
ax.plot(x, y, z, label="Traiettoria drone", color="blue")
ax.set_title("Traiettoria 3D di un drone")
ax.set_xlabel("X (m)")
ax.set_ylabel("Y (m)")
ax.set_zlabel("Altitudine (m)")
ax.legend()
plt.show()

#Esempio 2
fig = plt.figure(figsize=(8,6))
ax = fig.add_subplot(111, projection="3d")

lat = np.random.uniform(-10, 10, 100)
lon = np.random.uniform(-10, 10, 100)
depth = np.random.uniform(0, 30, 100)
magnitude = np.random.uniform(3, 7, 100)

sc = ax.scatter(lon, lat, -depth, c=magnitude, cmap="hot", s=magnitude*10, alpha=0.7)
plt.colorbar(sc, ax=ax, label="Magnitudo")
ax.set_title("Terremoti simulati")
ax.set_xlabel("Longitudine")
ax.set_ylabel("Latitudine")
ax.set_zlabel("Profondità (km)")
plt.show()

#Esempio 3
x = np.linspace(-5, 5, 50)
y = np.linspace(-5, 5, 50)
X, Y = np.meshgrid(x, y)
Z = np.exp(-0.1*(X**2 + Y**2)) * 20

fig = plt.figure(figsize=(8,6))
ax = fig.add_subplot(111, projection="3d")
surf = ax.plot_surface(X, Y, Z, cmap="terrain", alpha=0.9)
plt.colorbar(surf, shrink=0.5, label="Altitudine (m)")
ax.set_title("Superficie topografica")
plt.show()

#Esempio 4
fig = plt.figure(figsize=(10,7))
ax = fig.add_subplot(111, projection="3d")

x = np.linspace(-5, 5, 30)
y = np.linspace(-5, 5, 30)
X, Y = np.meshgrid(x, y)
Z = np.sin(X)*np.cos(Y) * 5

ax.plot_wireframe(X, Y, Z, color="black", alpha=0.5)
ax.contour(X, Y, Z, zdir="z", offset=-5, cmap="coolwarm")
ax.set_title("Wireframe + contorni - esperimento fisico")
plt.show()