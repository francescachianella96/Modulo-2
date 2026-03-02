import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

np.random.seed(42)

df= pd.DataFrame({
    "Età": np.random.normal(40, 12, 500),
    "Spesa_mensile": np.random.gamma(4, 50, 500),
    "Genere": np.random.choice(["F", "M"], 500),
    "Regione": np.random.choice(["Nord", "Centro", "Sud"], 500)
})

plt.figure(figsize=(12,6))

sns.violinplot(data=df, x="Regione", y="Spesa_mensile", hue="Genere", split=True, inner="quartile", palette="Set2")
sns.stripplot(data=df, x="Regione", y="Spesa_mensile", hue="Genere", dodge=True, size=3, alpha=0.6, linewidth=0.5)
plt.title("Distribuzione della spesa mensile per regione")
# in questo modo andiamo a togliere la duplicazione delle legende sovrapposte per hue="Genere"
plt.legend([], [], frameon=False)
plt.show()

df_perf = pd.DataFrame({
    "budget": np.random.uniform(10000, 100000, 200),
    "Vendite": np.random.uniform(5000, 120000, 200),
    "Campagne": np.random.randint(1, 10, 200),
    "Soddisfazione": np.random.uniform(60, 100, 200)
})

corr = df_perf.corr(numeric_only=True)
sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f", linewidths=0.5)
plt.title("Matrice di correlazione tra variabili di business")
plt.show()

sns.pairplot(df_perf, diag_kind="kde", kind="reg", corner=True)
plt.suptitle("Analisi multivariata delle performance aziendali", y=1.02)
plt.show()

df_cluster = pd.DataFrame({
    "Età": np.random.normal(40, 12, 300),
    "Spesa": np.random.gamma(4, 50, 300),
    "Visite_settimanali": np.random.randint(1, 10, 300)
})

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()
X = scaler.fit_transform(df_cluster)
kmeans= KMeans(n_clusters=3, random_state=42)
df_cluster["Cluster"] = kmeans.fit_predict(X)

plt.figure(figsize=(8,6))
sns.scatterplot(data=df_cluster, x="Età", y="Spesa", hue="Cluster", palette="Set1", alpha=0.7, s=70)
sns.kdeplot(data=df_cluster, x="Età", y="Spesa", hue="Cluster",levels=4, alpha=0.3, linewidht=1)
plt.title("Clustering clienti basato su età e spesa")
plt.show()

mesi = pd.date_range("2023-01", periods=12, freq="ME")
df_dash = pd.DataFrame({
    "Mese": np.tile(mesi, 3),
    "Vendite": np.random.randint(5000, 20000, 36),
    "Regione": np.repeat(["Nord", "Centro", "Sud"], 12) 
})

fig, axes = plt.subplots(2, 2, figsize=(12,8))

sns.lineplot(ax=axes[0,0], data=df_dash, x="Mese", y="Vendite", hue="Regione", marker="o")
axes[0,0].set_title("Andamento vendite mensili per regione")

sns.boxplot(ax=axes[0,1], data=df_dash, x="Regione", y="Vendite", palette="Set3")
axes[0,1].set_title("Distribuzione vendite per regione")

sns.kdeplot(ax=axes[1,0], data=df_dash, x="Vendite", hue="Regione", fill=True, alpha=0.4)
axes[1,0].set_title("Distribuzione densità vewndite")

pivot = df_dash.pivot_table(values="Vendite", index="Regione", columns=df_dash["Mese"].dt.strftime("%b"))
sns.heatmap(ax=axes[1,1], data=pivot, annot=True, fmt=".0f", cmap="YlOrRd")
axes[1,1].set_title("Heatmap vendite per mese e regione")

plt.tight_layout()
plt.show()

# Tema aziendale personalizzato
custom_palette = ["#004E89", "#1A659E", "#F7C59F", "#F79D65"]
sns.set_theme(style="whitegrid", rc={"axes.facecolor":"#FAFAFA", "figure.facecolor":"#FFFFFF"})
sns.set_palette(custom_palette)

# Dataset simulato di sentiment NLP per prodotto
df_sent = pd.DataFrame({
    "Prodotto": np.random.choice(["App", "Sito Web", "Supporto"], 300),
    "Sentiment": np.random.choice(["Positivo", "Neutro", "Negativo"], 300),
    "Score": np.random.uniform(0, 1, 300)
})

# Conteggio sentiment
sent_counts = df_sent.groupby(["Prodotto", "Sentiment"]).size().reset_index(name="Conteggio")

# Grafico combinato barplot + annotazioni
plt.figure(figsize=(8,5))
ax = sns.barplot(data=sent_counts, x="Prodotto", y="Conteggio", hue="Sentiment")
for c in ax.containers:
    ax.bar_label(c, fmt="%.0f", label_type="edge", fontsize=9, color="#333", padding=2)

plt.title("Distribuzione sentiment per prodotto - Report aziendale")
plt.show()