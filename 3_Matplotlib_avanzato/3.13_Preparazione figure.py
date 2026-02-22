#Esempio 1
import matplotlib.pyplot as plt
import numpy as np

# Dati sintetici
x = np.linspace(0, 5, 50)
y = np.exp(x)

fig, ax = plt.subplots(figsize=(3.35, 2.5))  # circa 85 mm x 63 mm

ax.plot(x, y, linewidth=1.5, label="Crescita esponenziale")
ax.set_title("Crescita esponenziale", fontsize=10)
ax.set_xlabel("Tempo", fontsize=9)
ax.set_ylabel("Valore", fontsize=9)
ax.legend(fontsize=8)

# Salvataggio in formati diversi
plt.savefig("grafico_pubblicazione.png", dpi=300, bbox_inches="tight")  # Raster
plt.savefig("grafico_pubblicazione.pdf", dpi=300, bbox_inches="tight")  # Vettoriale
plt.show()

#Esempio 2
import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.cos(x)
y3 = np.sin(x) + np.cos(x)

fig, ax = plt.subplots(figsize=(3.35, 2.5))

# Stili diversi per garantire leggibilità anche in bianco e nero
ax.plot(x, y1, linestyle="-", linewidth=1.5, label="Seno")
ax.plot(x, y2, linestyle="--", linewidth=1.5, label="Coseno")
ax.plot(x, y3, linestyle=":", linewidth=1.5, label="Seno+Coseno")

ax.set_title("Funzioni trigonometriche", fontsize=10)
ax.set_xlabel("Asse X", fontsize=9)
ax.set_ylabel("Valore", fontsize=9)
ax.legend(fontsize=8)

plt.savefig("grafico_bn.png", dpi=300, bbox_inches="tight")

#Esempio 3
import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 20, 200)
y = np.sin(x) / x

fig, ax = plt.subplots(figsize=(3.35, 2.5))

ax.plot(x, y, linewidth=1.5, marker="o", markersize=3, label="sin(x)/x")

# Annotazione di un punto importante
max_idx = np.argmax(y)
ax.annotate("Massimo locale",
            xy=(x[max_idx], y[max_idx]),
            xytext=(x[max_idx]+2, y[max_idx]+0.1),
            arrowprops=dict(arrowstyle="->", lw=1))

ax.set_title("Funzione sin(x)/x con annotazioni", fontsize=10)
ax.set_xlabel("x", fontsize=9)
ax.set_ylabel("Valore", fontsize=9)
ax.legend(fontsize=8)

plt.savefig("grafico_annotazioni.png", dpi=300, bbox_inches="tight")
plt.show()