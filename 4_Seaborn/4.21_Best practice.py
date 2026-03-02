import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

np.random.seed(0)

df = pd.DataFrame({
    "mese": np.tile(np.arange(1,13), 3),
    "anno": np.repeat([2022, 2023, 2024], 12),
    "valore": np.random.randint(50, 200, 36),
    "categoria": np.repeat(["A", "B", "C"], 12)
})

fig, axes = plt.subplots(2, 2, figsize=(12,8))

sns.lineplot(data=df, x="mese", y="valore", hue="anno", marker="o", ax =axes[0,0])
axes[0,0].set_title("Trend mensile per anno")

sns.barplot(data=df, x="mese", y="valore", hue="categoria", ax =axes[0,1])
axes[0,1].set_title("Confronto categorie")

sns.scatterplot(data=df, x="mese", y="valore", hue="categoria", ax =axes[1,0], legend=False, size="valore")
axes[1,0].set_title("Distribuzione valori per mese")

sns.boxplot(data=df, x="mese", y="valore", palette="Pastel1", ax =axes[1,1])
axes[1,1].set_title("Distribuzione per categoria")

plt.tight_layout()
plt.show()

