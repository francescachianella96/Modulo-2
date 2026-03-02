# esercizio 1 - heatmap di correlazione

import seaborn as sns
import matplotlib.pyplot as plt

df = sns.load_dataset("penguins")
corr = df.corr(numeric_only=True)

plt.figure(figsize=(7,6))

sns.heatmap(corr, annot=True, cmap="coolwarm")
plt.title("Matrice di correlazione di variabili")
plt.show()

# esempio 2 - grafici multipli con Facetgrid

df = sns.load_dataset("tips")
g = sns.FacetGrid(df, col="day", col_wrap=2, height=4)
g.map_dataframe(sns.histplot, x = "total_bill", bins=15, color="teal")
g.add_legend()
plt.suptitle("distribuzione dei conti per giorno", y=1.05)
plt.show()

# esempio 3 - dashboard statica con 3 pannelli

fig = plt.figure(figsize=(10,6))
gs = fig.add_gridspec(2,2)

ax1 = fig.add_subplot(gs[0,0])
ax2 = fig.add_subplot(gs[0,1])
ax3 = fig.add_subplot(gs[1,:])

sns.heatmap(df.corr(numeric_only=True), cmap="coolwarm", ax=ax1, cbar=False)
ax1.set_title("Correlazioni")

sns.scatterplot(data=df, x="total_bill", y="tip", ax=ax2, color="orange")
ax2.set_title("Relazione conto-mancia")

sns.barplot(data=df, x="day", y="total_bill", ax=ax3, palette="mako")
ax3.set_title("Media conto per giorno")

plt.tight_layout()
plt.show()