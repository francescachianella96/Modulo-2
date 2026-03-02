import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

np.random.seed(0)
df = pd.DataFrame({
    "altezza": np.random.normal(170, 10, 200),
    "peso": np.random.normal(65, 15, 200),
    "sesso": np.random.choice(["M", "F"], 200)
})

# esempio 1 - distribuzioni numeriche automatiche

# creazione funzione automatica
def plot_distributions (data, cols):
    for col in cols:
        plt.figure(figsize=(6,4))
        sns.histplot(data[col], kde=True, color="skyblue", alpha=0.6)
        plt.title(f"Distribuzione di {col}")
        plt.show()

plot_distributions (df, ["altezza", "peso"])

# esempio 2 - boxplot per figure categoriali

plt.figure(figsize=(8,5))

sns.boxenplot(data=df, x="sesso", y="peso", palette="Set2")
sns.stripplot(data=df, x="sesso", y="peso", color="black", size=3, alpha=0.5)
plt.title("Distribuzione peso per sesso")
plt.show()

# esempio 3 - Facetgrid integrato in pipeline

g =sns.FacetGrid(df, col="sesso", height=4)
g.map_dataframe(sns.histplot, x="peso", kde=True, color="coral")
g.add_legend()
plt.show()