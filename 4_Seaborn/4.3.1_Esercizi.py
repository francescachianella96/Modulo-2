# Esercizio 1
# Creare un boxplot della soddisfazione dei clienti suddivisa per fascia oraria e giorno, usando palette di colori distinte e linee spesse per i box.

import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

sns.set_theme(style="whitegrid")

# Simulazione dataset
np.random.seed(42)
giorni = ['Lun', 'Mar', 'Mer', 'Gio', 'Ven']
fasce = ['Mattina', 'Pomeriggio', 'Sera']
n_samples = 200

data = pd.DataFrame({
    'Giorno': np.random.choice(giorni, size=n_samples),
    'Fascia': np.random.choice(fasce, size=n_samples),
    'Soddisfazione': np.random.randint(1, 11, size=n_samples)
})

# Boxplot con palette personalizzata e linee spesse
plt.figure(figsize=(10,6))
sns.boxplot(
    data=data,
    x='Giorno',
    y='Soddisfazione',
    hue='Fascia',
    palette='Set2',
    linewidth=2
)
plt.title("Boxplot della soddisfazione clienti per fascia oraria e giorno", fontsize=14)
plt.ylabel("Soddisfazione (1-10)")
plt.xlabel("Giorno")
plt.legend(title="Fascia oraria")
plt.show()

# Esercizio 2
# Generare un violinplot che mostri la densità dei punteggi per giorno, includendo quartili e differenze tra fasce orarie.

plt.figure(figsize=(10,6))
sns.violinplot(
    data=data,
    x='Giorno',
    y='Soddisfazione',
    hue='Fascia',
    split=True,             # split per fascia oraria
    inner='quartile',       # mostra quartili
    palette='Pastel1'
)
plt.title("Violinplot della soddisfazione clienti per giorno e fascia oraria", fontsize=14)
plt.ylabel("Soddisfazione (1-10)")
plt.xlabel("Giorno")
plt.legend(title="Fascia oraria")
plt.show()

# Esercizio 3
# Combinare violinplot + boxplot, personalizzando trasparenza, colori e larghezza dei box.

plt.figure(figsize=(10,6))
# Violinplot sullo sfondo
sns.violinplot(
    data=data,
    x='Giorno',
    y='Soddisfazione',
    hue='Fascia',
    split=True,
    inner=None,           # nasconde quartili nel violin
    palette='Set3',
    alpha=0.6             # trasparenza
)
# Boxplot in overlay
sns.boxplot(
    data=data,
    x='Giorno',
    y='Soddisfazione',
    hue='Fascia',
    width=0.2,
    palette='Set2',
    fliersize=3,
    linewidth=2,
    dodge=True
)
plt.title("Combinazione Violinplot + Boxplot della soddisfazione clienti", fontsize=14)
plt.ylabel("Soddisfazione (1-10)")
plt.xlabel("Giorno")
# Evitiamo doppia legenda
handles, labels = plt.gca().get_legend_handles_labels()
plt.legend(handles[:3], labels[:3], title="Fascia oraria")
plt.show()