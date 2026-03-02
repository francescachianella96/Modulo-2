import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

df = sns.load_dataset("iris")

# Esempio 1 - creazione pairplot base
sns.pairplot(df)
plt.suptitle("Pairplot base del dataset Iris", y=1.02)
plt.show()

# Esempio 2 - creazione di pairplot con hue
# con diag_kind="kde" andiamo a sostituire gli istogrammi diagonali con le curve di densità
sns.pairplot(df, hue="species", diag_kind="kde", palette="Set2")
plt.suptitle("Pairplot con distinzione per specie", y=1.02)
plt.show()

# Esempio 3 - Paiplot con riduzione dimensionale del df

from sklearn.decomposition import PCA

# creazione di feature per selezionare solo colonne numeriche
# trasformazione delle colonne categoriali chiamandole PC1, etc
# ogni PC rappresenta le relazioni tra le colonne e la PCA in automatico sceglie le colonne per catturare la massima varianza
features = df.drop("species", axis=1)
pca = PCA(n_components=3)
component = pca.fit_transform(features)

# creazione nuovo dataframe con pca
df_pca = pd.DataFrame(component, columns=["PC1", "PC2", "PC3"])
df_pca["species"] = df["species"]

# creazione grafico
sns.pairplot(df_pca, hue="species", diag_kind="kde", palette="coolwarm")
plt.suptitle("Pairplot sulle componenti principali", y=1.02)
plt.show()