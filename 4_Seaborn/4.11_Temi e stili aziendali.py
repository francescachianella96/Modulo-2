#Esempio 1
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

np.random.seed(1)
df = pd.DataFrame({
    "categoria": np.repeat(["A", "B", "C"], 50),
    "valore": np.random.randn(150)
})

sns.set_theme(style="whitegrid")
sns.boxplot(data=df, x="categoria", y="valore", palette="deep")
plt.title("Tema predefinito: whitegrid")
plt.show()

#Esempio 2
custom_palette = ["#004488", "#BB5566", "#DDAA33"]
sns.set_palette(custom_palette)
sns.palplot(sns.color_palette())

sns.barplot(data=df, x="categoria", y="valore", ci=None)
plt.title("Palette personalizzata aziendale")
plt.show()

#Esempio 3
def set_tema_azienda():
    sns.set_theme(
        style="whitegrid",
        palette=["#002B5B", "#E43D40", "#F2C14E"],
        rc={
            "axes.facecolor": "#F8F9FA",
            "axes.labelcolor": "#002B5B",
            "xtick.color": "#333333",
            "ytick.color": "#333333",
            "font.family": "sans-serif",
            "font.size": 11,
            "axes.titlesize": 14,
            "axes.titleweight": "bold"
        }
    )

set_tema_azienda()
sns.lineplot(x=range(10), y=np.random.randn(10))
plt.title("Tema aziendale personalizzato")
plt.show()