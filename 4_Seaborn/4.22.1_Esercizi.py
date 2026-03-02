# Esercizio 1

# Heatmap con annotazioni statistiche

# Lineplot/Regplot temporale

# Distribuzione (violin/KDE)

# Boxplot categoriale con tema aziendale

import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# Impostazioni grafiche "tema aziendale"
sns.set_theme(style="whitegrid", palette="deep")
plt.rcParams["axes.titlesize"] = 13
plt.rcParams["axes.labelsize"] = 11

# Dataset d'esempio: andamento economico sintetico
np.random.seed(42)
mesi = pd.date_range("2023-01", periods=12, freq="M")
dati = pd.DataFrame({
    "Mese": mesi,
    "Vendite": np.random.randint(100, 300, size=12),
    "Profitti": np.random.randint(20, 80, size=12),
    "Categoria": np.random.choice(["A", "B", "C"], size=12)
})

#Heatmap con annotazioni statistiche (correlazioni)
plt.figure(figsize=(5,4))
corr = dati[["Vendite", "Profitti"]].corr()
sns.heatmap(corr, annot=True, cmap="crest", fmt=".2f")
plt.title("Heatmap delle Correlazioni")
plt.tight_layout()
plt.show()

#Lineplot/Regplot temporale
plt.figure(figsize=(7,4))
sns.regplot(data=dati, x=dati.index, y="Vendite", scatter=True, color="royalblue", line_kws={"color":"orange"})
plt.title("Trend delle Vendite nel Tempo")
plt.xlabel("Mesi (indice temporale)")
plt.ylabel("Vendite")
plt.tight_layout()
plt.show()

#Distribuzione KDE/Violin
plt.figure(figsize=(6,4))
sns.violinplot(data=dati, x="Categoria", y="Profitti", inner="quart", palette="muted")
plt.title("Distribuzione dei Profitti per Categoria")
plt.tight_layout()
plt.show()

#Boxplot categoriale con tema aziendale
plt.figure(figsize=(6,4))
sns.boxplot(data=dati, x="Categoria", y="Vendite", palette="Blues")
plt.title("Boxplot Vendite per Categoria (Tema Aziendale)")
plt.tight_layout()
plt.show()

# Esercizio 2

# Pairplot con regressioni e KDE

# Clustering KMeans e scatterplot/KDE 2D dei gruppi

# Annotazioni e legenda esplicativa

import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import pandas as pd

# Dataset d’esempio: pinguini (ottimo per visualizzazioni multivariate)
penguins = sns.load_dataset("penguins").dropna()

#Pairplot con regressioni e KDE
sns.pairplot(penguins, diag_kind="kde", kind="reg", hue="species", corner=True)
plt.suptitle("Pairplot con Regressioni e KDE – Dataset Pinguini", y=1.02)
plt.show()

#Clustering KMeans
X = penguins[["bill_length_mm", "bill_depth_mm", "flipper_length_mm"]]
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

kmeans = KMeans(n_clusters=3, random_state=42, n_init="auto")
penguins["Cluster"] = kmeans.fit_predict(X_scaled)

#Scatterplot dei cluster + KDE 2D
plt.figure(figsize=(8,5))
sns.scatterplot(data=penguins, x="bill_length_mm", y="bill_depth_mm", hue="Cluster", palette="Set2", s=70, edgecolor="black")
sns.kdeplot(data=penguins, x="bill_length_mm", y="bill_depth_mm", hue="Cluster", alpha=0.3)
plt.title("Cluster KMeans su Misure del Becco")
plt.xlabel("Lunghezza Becco (mm)")
plt.ylabel("Profondità Becco (mm)")
plt.legend(title="Cluster Assegnato")
plt.tight_layout()
plt.show()

# Annotazioni aggiuntive (centroidi)
centroidi = kmeans.cluster_centers_
centroidi_originali = scaler.inverse_transform(centroidi)

plt.figure(figsize=(8,5))
sns.scatterplot(data=penguins, x="bill_length_mm", y="bill_depth_mm", hue="Cluster", palette="Set2", s=60)
plt.scatter(centroidi_originali[:,0], centroidi_originali[:,1], c="black", marker="X", s=200, label="Centroidi")
plt.title("Cluster KMeans con Centroidi Annotati")
plt.legend()
plt.tight_layout()
plt.show()

# Esercizio 3

# Distribuzioni di punteggi e categorie

# Andamento temporale del sentiment (lineplot)

# Grafici misti (barplot, swarmplot, heatmap) con tema personalizzato

import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

sns.set_theme(style="whitegrid", palette="mako")

# Dataset simulato: sentiment utenti e punteggi nel tempo
np.random.seed(42)
date = pd.date_range("2023-01-01", periods=30)
dati = pd.DataFrame({
    "Data": date,
    "Punteggio": np.random.normal(70, 10, 30).clip(40, 100),
    "Sentiment": np.random.choice(["Positivo", "Neutro", "Negativo"], size=30),
    "Categoria": np.random.choice(["Prodotto A", "Prodotto B", "Prodotto C"], size=30)
})

#Distribuzioni di punteggi e categorie
plt.figure(figsize=(7,4))
sns.kdeplot(data=dati, x="Punteggio", hue="Categoria", fill=True, alpha=0.5)
plt.title("Distribuzione dei Punteggi per Categoria")
plt.xlabel("Punteggio (%)")
plt.tight_layout()
plt.show()

#Andamento temporale del sentiment (lineplot)
sent_media = dati.groupby("Data")["Punteggio"].mean().reset_index()
plt.figure(figsize=(8,4))
sns.lineplot(data=sent_media, x="Data", y="Punteggio", marker="o", color="teal")
plt.title("Andamento Temporale del Punteggio Medio (Sentiment Generale)")
plt.xlabel("Data")
plt.ylabel("Punteggio Medio (%)")
plt.tight_layout()
plt.show()

#Grafici misti con tema personalizzato
fig, axes = plt.subplots(1, 3, figsize=(18,5))
sns.barplot(data=dati, x="Categoria", y="Punteggio", ax=axes[0], palette="viridis")
sns.swarmplot(data=dati, x="Categoria", y="Punteggio", ax=axes[1], hue="Sentiment", dodge=True, size=6)
pivot = dati.pivot_table(values="Punteggio", index="Categoria", columns="Sentiment", aggfunc="mean")
sns.heatmap(pivot, annot=True, cmap="coolwarm", ax=axes[2], fmt=".1f")

axes[0].set_title("Media dei Punteggi per Categoria")
axes[1].set_title("Distribuzione dei Punteggi e Sentiment")
axes[2].set_title("Heatmap Media Punteggi per Categoria e Sentiment")

plt.suptitle("Dashboard Multigrafico – Analisi Sentiment e Performance", fontsize=15, weight="bold")
plt.tight_layout(rect=[0,0,1,0.96])
plt.show()