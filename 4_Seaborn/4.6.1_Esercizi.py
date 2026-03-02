# Esercizio 1
# Creare un pairplot di un dataset a scelta, osservando le correlazioni tra variabili numeriche.

import seaborn as sns
import matplotlib.pyplot as plt

# Dataset penguins
penguins = sns.load_dataset("penguins").dropna()

# Pairplot base
sns.pairplot(penguins)
plt.suptitle("Pairplot base: correlazioni tra variabili numeriche", y=1.02)
plt.show()

# Esercizio 2
# Aggiungere il parametro hue per distinguere categorie e confrontare la distribuzione dei gruppi.

sns.pairplot(
    penguins,
    hue="species",       # distingue le specie
    palette="Set2"
)
plt.suptitle("Pairplot con hue: confronto tra specie", y=1.02)
plt.show()

# Esercizio 3
# Usare corner=True e diag_kind="kde" per leggibilità; applicare PCA e generare pairplot sulle componenti principali.

from sklearn.decomposition import PCA
import pandas as pd

# Selezione solo variabili numeriche
numerical_cols = penguins.select_dtypes(include='number').columns
X = penguins[numerical_cols]

# PCA: 3 componenti principali
pca = PCA(n_components=3)
X_pca = pca.fit_transform(X)

# Creazione DataFrame con componenti principali
pca_df = pd.DataFrame(X_pca, columns=["PC1","PC2","PC3"])
pca_df["species"] = penguins["species"].values

# Pairplot PCA con corner=True e diag_kind="kde"
sns.pairplot(
    pca_df,
    hue="species",
    palette="Set1",
    diag_kind="kde",
    corner=True
)
plt.suptitle("Pairplot sulle componenti principali (PCA) con corner e KDE", y=1.02)
plt.show()
