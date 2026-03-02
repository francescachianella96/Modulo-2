import seaborn as sns
import matplotlib.pyplot as plt

tips = sns.load_dataset("tips")
sns.set_theme(style="whitegrid")

# Jointplot KDE con hue e rug plot marginali
g = sns.jointplot(
    data=tips,
    x="total_bill",
    y="tip",
    hue="sex",
    kind="kde",
    fill=True,
    marginal_kws=dict(rug=True),  # rimosso 'kind'
    palette="Set2",
    height=7
)
g.fig.suptitle("Jointplot KDE: total_bill vs tip per sesso", y=1.02)
plt.show()

# Esercizio 2
# Costruire un Comparison Plot combinato di violinplot, boxplot e punti sovrapposti, confrontando almeno due variabili categoriali.

plt.figure(figsize=(10,6))

# Violinplot
sns.violinplot(
    data=tips,
    x="day",
    y="total_bill",
    hue="sex",
    palette="Pastel1",
    split=True,
    inner=None
)

# Boxplot sovrapposto
sns.boxplot(
    data=tips,
    x="day",
    y="total_bill",
    hue="sex",
    palette="Set2",
    fliersize=0,
    width=0.2,
    dodge=True
)

# Scatter points sovrapposti
sns.stripplot(
    data=tips,
    x="day",
    y="total_bill",
    hue="sex",
    palette="Set1",
    dodge=True,
    size=5,
    alpha=0.5
)

plt.title("Comparison Plot combinato: violin + box + punti")
plt.ylabel("Total Bill")
plt.xlabel("Day")
plt.legend([],[], frameon=False)  # Evita doppia legenda
plt.show()

# Esercizio 3
# Creare un FacetGrid avanzato che mostri scatterplot e KDE per più categorie, aggiungendo legenda e differenziazione per gruppi.

g = sns.FacetGrid(
    tips,
    col="time",
    row="smoker",
    hue="sex",
    margin_titles=True,
    palette="Set1",
    height=4,
    aspect=1
)
g.map_dataframe(sns.scatterplot, x="total_bill", y="tip", alpha=0.6, s=40)
g.map_dataframe(sns.kdeplot, x="total_bill", y="tip", levels=5, color="gray", alpha=0.3)

g.add_legend(title="Sex")
g.set_axis_labels("Total Bill", "Tip")
g.fig.subplots_adjust(top=0.9)
g.fig.suptitle("FacetGrid scatter + KDE: tip vs total_bill per time, smoker e sesso")
plt.show()