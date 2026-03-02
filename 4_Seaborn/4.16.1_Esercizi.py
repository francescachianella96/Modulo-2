# Esercizio 1
# Creare una heatmap di correlazione per un dataset a scelta, con annotazioni e barra colore personalizzata.

import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# Dataset esempio: Iris
from sklearn.datasets import load_iris
iris = load_iris()
df = pd.DataFrame(iris.data, columns=iris.feature_names)

# Calcolo matrice di correlazione
corr = df.corr()

plt.figure(figsize=(8,6))
sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", cbar_kws={'label':'Correlazione'})
plt.title("Heatmap di correlazione - Iris")
plt.show()


# Esercizio 2
# Costruire una griglia di subplot che confronti la distribuzione di una variabile numerica su più categorie.

# Usiamo il dataset tips di Seaborn
tips = sns.load_dataset("tips")

fig, axes = plt.subplots(1, 3, figsize=(15,5), sharey=True)
sns.histplot(tips[tips['day']=='Thur']['total_bill'], kde=True, ax=axes[0], color='skyblue')
axes[0].set_title("Giovedì")
sns.histplot(tips[tips['day']=='Fri']['total_bill'], kde=True, ax=axes[1], color='lightgreen')
axes[1].set_title("Venerdì")
sns.histplot(tips[tips['day']=='Sat']['total_bill'], kde=True, ax=axes[2], color='salmon')
axes[2].set_title("Sabato")
fig.suptitle("Distribuzione dei total_bill per giorno")
plt.show()


# Esercizio 3
# Realizzare una dashboard statica che combini tre grafici diversi (scatterplot, boxplot e barplot).
# Applicare almeno due best practice di visual design per chiarezza e coerenza: palette coerente e titoli chiari.

fig, axes = plt.subplots(2, 2, figsize=(12,10))
fig.delaxes(axes[1,1])  # rimuovo l'ultimo subplot vuoto

# Scatterplot
sns.scatterplot(x='total_bill', y='tip', hue='sex', data=tips, ax=axes[0,0], palette='Set2')
axes[0,0].set_title("Scatter: Total Bill vs Tip")

# Boxplot
sns.boxplot(x='day', y='total_bill', data=tips, palette='Set2', ax=axes[0,1])
axes[0,1].set_title("Boxplot: Total Bill per giorno")

# Barplot
sns.barplot(x='day', y='tip', data=tips, palette='Set2', ax=axes[1,0])
axes[1,0].set_title("Barplot: Tip medio per giorno")

# Best practice aggiuntive: griglie leggere e leggenda chiara
for ax in axes.flat:
    ax.grid(True, linestyle='--', alpha=0.5)

plt.tight_layout()
plt.show()