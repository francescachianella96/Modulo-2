import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

np.random.seed(0)
df = pd.DataFrame({
    "altezza": np.random.normal(170, 10, 200),
    "peso": np.random.normal(65, 15, 200),
    "sesso": np.random.choice(["M", "F"], 200),
    "gruppo": np.random.choice(["A", "B"], 200)
})

# esempio 1 - jointplot con KDE 2D
sns.jointplot(data=df, x="altezza", y="peso", hue="sesso", kind="kde", fill=True, alpha=0.5)
plt.show()

# esempio 2 - comparison plot
plt.figure(figsize=(8,5))
sns.violinplot(data=df, x="sesso", y="peso", inner=None, palette="Pastel1")
sns.boxplot(data=df, x="sesso", y="peso", width=0.2, palette="Set2")
sns.stripplot(data=df, x="sesso", y="peso", hue="gruppo", dodge=True, size=4, alpha=0.7)
plt.title("Comparison plot combinato")
plt.show()

# esempio 3 - facetgrid avanzato
g = sns.FacetGrid(df, col="gruppo", row="sesso", height=4)
g.map_dataframe(sns.scatterplot, x="altezza", y="peso", hue="sesso", alpha=0.7)
g.map_dataframe(sns.kdeplot, x="altezza", y="peso", levels=4, color="r", alpha=0.3)
g.add_legend()
plt.show()