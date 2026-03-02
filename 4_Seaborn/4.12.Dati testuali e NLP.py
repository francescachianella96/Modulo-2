# esempio 1 - distribuzione parole più frequenti

import seaborn as sns
import matplotlib.pyplot as plt
from collections import Counter

testo = "Data Science è un campo affascinante. La scienza dei dati unisce statistica, programmazione e analisi."
parole= [p.lower() for p in testo.split()]

frequenze = Counter(parole)
# crazione df dummy che servirà solo come struttura vuota per seaborn
df_freq = sns.load_dataset("tips").iloc[:len(frequenze)]
df_freq["parola"] = list(frequenze.keys())
df_freq["conteggio"] = list(frequenze.values())

sns.barplot(data=df_freq, x="parola", y="conteggio", palette="crest")
plt.title("Frequenza delle parole")
plt.show()

# esempio 2 - visualizzazione embedding con PCA

from sklearn.decomposition import PCA
import pandas as pd
import numpy as np

np.random.seed(0)
embeddings = np.random.rand(10, 50)
pca= PCA(n_components=2)
ridotto = pca.fit_transform(embeddings)

df = pd.DataFrame(ridotto, columns=["PC1", "PC2"])
df["parola"] = [f"word{i}" for i in range(10)]

sns.scatterplot(data=df, x="PC1", y="PC2", hue="parola", palette="tab10")
plt.title("Visualizzazione embedding con PCA")
plt.show()

# esempio 3 - creazione distribuzione del sentiment

np.random.seed(1)
np.random.seed(1)
df_sentiment = pd.DataFrame({
    "categoria": np.random.choice(["positiva", "negativa", "neutra"], 200),
    "valore": np.random.normal(0, 1, 200)
})

sns.boxplot(data=df, x="categoria", y="valore", palette="Set2")
plt.title("Distribuzione del sentiment per categoria")
plt.show()