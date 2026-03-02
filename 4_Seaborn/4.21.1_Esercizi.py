# Esercizio 1
# Creare una dashboard combinata con lineplot e scatterplot, evidenziando trend e distribuzioni dei dati.

import seaborn as sns
import matplotlib.pyplot as plt

# Dataset di esempio: andamento temporale dei passeggeri aerei
data = sns.load_dataset("flights")

# Creazione figura e assi
fig, ax = plt.subplots(figsize=(10,6))

# Lineplot per mostrare il trend
sns.lineplot(data=data, x="year", y="passengers", ax=ax, color="royalblue", marker="o", label="Trend passeggeri")

# Scatterplot per evidenziare la distribuzione mensile
sns.scatterplot(data=data, x="year", y="passengers", hue="month", palette="viridis", ax=ax, s=60, alpha=0.8, edgecolor="black")

# Miglioramenti estetici
ax.set_title("Trend e Distribuzione dei Passeggeri Aerei (1949–1960)", fontsize=14)
ax.set_xlabel("Anno")
ax.set_ylabel("Numero di Passeggeri")
ax.legend(title="Mese", bbox_to_anchor=(1.05,1), loc='upper left')
sns.despine()

plt.tight_layout()
plt.show()

# Esercizio 2
# Progettare un barplot con palette coerente, aggiungendo annotazioni su valori chiave.

import seaborn as sns
import matplotlib.pyplot as plt

# Dataset di esempio: propensione all'acquisto per categoria
data = sns.load_dataset("tips")
media_per_giorno = data.groupby("day")["total_bill"].mean().reset_index()

# Barplot con palette coerente
plt.figure(figsize=(8,5))
palette = sns.color_palette("crest", len(media_per_giorno))
bar = sns.barplot(data=media_per_giorno, x="day", y="total_bill", palette=palette)

# Annotazioni sui valori chiave
for i, val in enumerate(media_per_giorno["total_bill"]):
    plt.text(i, val + 0.5, f"{val:.2f}", ha='center', fontsize=10, weight='bold')

plt.title("Spesa Media per Giorno", fontsize=14)
plt.xlabel("Giorno della settimana")
plt.ylabel("Spesa media ($)")
sns.despine()
plt.tight_layout()
plt.show()

# Esercizio 3
# Realizzare una figura multipannello con boxplot, lineplot e scatter, applicando best practice di leggibilità, colore e layout.

import seaborn as sns
import matplotlib.pyplot as plt

# Dataset di esempio: dati sui pinguini
penguins = sns.load_dataset("penguins").dropna()

# Creazione della figura multipannello
fig, axes = plt.subplots(1, 3, figsize=(18,5))

# Boxplot
sns.boxplot(data=penguins, x="species", y="body_mass_g", palette="pastel", ax=axes[0])
axes[0].set_title("Distribuzione della Massa Corporea", fontsize=12)
axes[0].set_xlabel("Specie")
axes[0].set_ylabel("Massa corporea (g)")

# Lineplot (valore medio per specie)
media_mass = penguins.groupby("species")["body_mass_g"].mean().reset_index()
sns.lineplot(data=media_mass, x="species", y="body_mass_g", marker="o", color="royalblue", ax=axes[1])
axes[1].set_title("Media Massa Corporea per Specie", fontsize=12)
axes[1].set_xlabel("Specie")
axes[1].set_ylabel("Massa media (g)")

# Scatterplot
sns.scatterplot(data=penguins, x="bill_length_mm", y="bill_depth_mm",
                hue="species", style="sex", palette="Set2", ax=axes[2], s=70, edgecolor="black")
axes[2].set_title("Relazione tra Lunghezza e Profondità del Becco", fontsize=12)
axes[2].set_xlabel("Lunghezza becco (mm)")
axes[2].set_ylabel("Profondità becco (mm)")

# Miglioramenti globali
sns.despine()
plt.suptitle("Analisi Multipannello sui Pinguini", fontsize=15, weight="bold")
plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.show()