import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
from scipy import stats
import numpy as np

np.random.seed(0)
# con columns=list("ABCDE") andiamo ad assegnare a 5 campi le lettere
df = pd.DataFrame(np.random.randn(50, 5), columns=list("ABCDE"))

# calcolo correlazione di pearson (da -1 a 1)
corr = df.corr()

# matrice dei p-value associata ad ogni correlazione
# con - np.eye(len(df.columns) azzeriamo la diagonale, che avvrebbe correlazione = 0 con se stessa
pvals = df.corr(method=lambda x, y: stats.pearsonr(x, y)[1]) - np.eye(len(df.columns))

# creazione maschera per nascondere la metà della matrice simmetrica
mask = np.triu(np.ones_like(corr, dtype=bool))

sns.heatmap(corr, mask=mask, annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Heatmap triangolare delle correlazioni")
plt.show()

# Esempio 2 - creazione clustered heatmap con dendogrammi

sns.clustermap(corr, cmap="vlag", center=0, annot=True)
plt.suptitle("Clustered Heatmap con dendogrammi", y=1.01)
plt.show()

# Esempio 3 - Creazione heatmap con media e dev-std

data = pd.DataFrame({
    "categoria": np.repeat(["A", "B", "C"], 10),
    "gruppo": np.tile(["X", "Y", "Z"], 10),
    "valore": np.random.rand(30)*10
})

pivot = data.pivot_table(values="valore", index = "categoria", columns="gruppo", aggfunc=[np.mean, np.std])

sns.heatmap(pivot["mean"], annot=True, cmap="YlGnBu")
plt.title("Heatmap delle medie per categorie e gruppo")
plt.show()