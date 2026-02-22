#Esempio 1
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Dataset sintetico con 1 milione di punti
x = np.linspace(0, 100, 1_000_000)
y = np.sin(x) + np.random.normal(0, 0.5, len(x))
df = pd.DataFrame({"x": x, "y": y})

# Sampling del 1%
df_sample = df.sample(frac=0.01, random_state=42)

plt.figure(figsize=(10,5))
plt.scatter(df_sample["x"], df_sample["y"], alpha=0.6)
plt.title("Sampling casuale del 1% dei dati")
plt.xlabel("x")
plt.ylabel("y")
plt.show()

#Esempio 2
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

x_data, y_data = [], []
fig, ax = plt.subplots()
line, = ax.plot([], [], lw=2)
ax.set_xlim(0, 100)
ax.set_ylim(-2, 2)

def init():
    line.set_data([], [])
    return line,

def update(frame):
    x_data.append(frame)
    y_data.append(np.sin(frame/5) + np.random.normal(0,0.1))
    if len(x_data) > 100:  # buffer circolare
        x_data.pop(0)
        y_data.pop(0)
    line.set_data(x_data, y_data)
    return line,

ani = FuncAnimation(fig, update, frames=np.arange(0,200), init_func=init, blit=True, interval=50)
plt.show()

#Esempio 3
df["categoria"] = np.random.choice(["A","B","C"], size=len(df))
df_sample_strat = df.groupby("categoria", group_keys=False).apply(lambda x: x.sample(frac=0.005))

plt.figure(figsize=(10,5))
for cat in ["A","B","C"]:
    subset = df_sample_strat[df_sample_strat["categoria"]==cat]
    plt.scatter(subset["x"], subset["y"], label=f"Categoria {cat}", alpha=0.6)
plt.legend()
plt.title("Sampling stratificato per categoria")
plt.show()

#Esempio 4
fig, ax = plt.subplots()
line, = ax.plot([], [], lw=2)
ax.set_xlim(0, 50)
ax.set_ylim(-2, 2)

x_data, y_data = [], []

for i in range(200):
    x_data.append(i)
    y_data.append(np.sin(i/5) + np.random.normal(0,0.1))
    if len(x_data) > 50:
        x_data = x_data[-50:]
        y_data = y_data[-50:]
    line.set_data(x_data, y_data)
    plt.pause(0.05)
plt.show()