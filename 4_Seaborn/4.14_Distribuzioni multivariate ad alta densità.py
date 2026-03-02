import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

# esempio 1 - analisi di correlazione multivariata

np.random.seed(0)

df = pd.DataFrame(np.random.rand(200, 5), columns=list("ABCDE"))

plt.figure(figsize=(6,5))
sns.heatmap(df.corr(), annot=True, cmap="coolwarm")
plt.title("Matrice di correlazione tra variabili")
plt.show()

# esempio 2 - PCA

from sklearn.decomposition import PCA
pca = PCA(n_components=2)
components = pca.fit_transform(df)
plt.scatter(components[:,0], components[:,1], c="coral", alpha=0.6)
plt.title("Proiezione PCA dei dati multivariati")
plt.xlabel("Componente principale 1")
plt.ylabel("Componente principale 2")
plt.show()