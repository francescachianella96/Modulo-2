# Esercizio 1
# Creare una funzione che generi automaticamente histogram e KDE per tutte le variabili numeriche di un dataset a scelta.

import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import os

# Dataset esempio: Iris
from sklearn.datasets import load_iris
iris = load_iris()
df = pd.DataFrame(iris.data, columns=iris.feature_names)

def plot_hist_kde(df, save_dir="plots_hist_kde"):
    """
    Per ogni colonna numerica del DataFrame:
    - Genera histogram + KDE
    - Salva i grafici in cartella specificata
    """
    if not os.path.exists(save_dir):
        os.makedirs(save_dir)

    numeric_cols = df.select_dtypes(include='number').columns
    for col in numeric_cols:
        plt.figure(figsize=(8,5))
        sns.histplot(df[col], kde=True, color="skyblue", bins=20)
        plt.title(f"Histogram + KDE: {col}")
        plt.xlabel(col)
        plt.ylabel("Frequenza")
        plt.tight_layout()
        plt.savefig(os.path.join(save_dir, f"{col}_hist_kde.png"))
        plt.close()  # Chiude la figura per liberare memoria

# Eseguo la funzione
plot_hist_kde(df)


# Esercizio 2
# Realizzare una dashboard statica che includa almeno due boxplot per variabili categoriali differenti,
# aggiungendo punti sovrapposti per visualizzare meglio i dati.

# Dataset esempio: Tips di Seaborn
tips = sns.load_dataset("tips")

fig, axes = plt.subplots(1, 2, figsize=(12,5))

# Boxplot con punti sovrapposti per 'day'
sns.boxplot(x='day', y='total_bill', data=tips, ax=axes[0], palette='Set2')
sns.stripplot(x='day', y='total_bill', data=tips, ax=axes[0], color='black', alpha=0.5)
axes[0].set_title("Boxplot + punti: Total Bill per giorno")

# Boxplot con punti sovrapposti per 'sex'
sns.boxplot(x='sex', y='tip', data=tips, ax=axes[1], palette='Set2')
sns.stripplot(x='sex', y='tip', data=tips, ax=axes[1], color='black', alpha=0.5)
axes[1].set_title("Boxplot + punti: Tip per sesso")

plt.tight_layout()
plt.show()


# Esercizio 3
# Integrare un FacetGrid in una pipeline semplice, in modo da analizzare più gruppi contemporaneamente 
# e salvare i grafici in cartelle dedicate. Documentare il tutto con commenti.

def facetgrid_pipeline(df, x_var, y_var, hue_var, col_var, save_dir="facetgrid_plots"):
    """
    - Crea un FacetGrid di Seaborn
    - Permette di visualizzare più sottogruppi contemporaneamente
    - Salva i grafici nella cartella dedicata
    """
    if not os.path.exists(save_dir):
        os.makedirs(save_dir)

    g = sns.FacetGrid(df, col=col_var, hue=hue_var, height=4, aspect=1)
    g.map_dataframe(sns.scatterplot, x=x_var, y=y_var)
    g.add_legend()
    g.fig.subplots_adjust(top=0.85)
    g.fig.suptitle(f"FacetGrid: {y_var} vs {x_var} per {col_var} con hue={hue_var}")
    
    # Salvo il grafico
    filepath = os.path.join(save_dir, f"facetgrid_{y_var}_vs_{x_var}.png")
    g.savefig(filepath)
    plt.close()

# Eseguo la pipeline su dataset tips
facetgrid_pipeline(tips, x_var='total_bill', y_var='tip', hue_var='sex', col_var='day')