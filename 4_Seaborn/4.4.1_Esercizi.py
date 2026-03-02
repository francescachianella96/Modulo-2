# Esercizio 1
# Creare uno stripplot della soddisfazione dei clienti suddivisa per giorno e fascia, 
# utilizzando colori distinti per fascia e regolando il jitter.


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

# Stripplot con palette e jitter
plt.figure(figsize=(10,6))
sns.stripplot(
    data=data,
    x='Giorno',
    y='Soddisfazione',
    hue='Fascia',
    palette='Set2',
    jitter=0.2,
    dodge=True
)
plt.title("Stripplot: soddisfazione clienti per giorno e fascia", fontsize=14)
plt.ylabel("Soddisfazione (1-10)")
plt.xlabel("Giorno")
plt.legend(title="Fascia oraria")
plt.show()

# Esercizio 2
# Generare uno swarmplot della stessa distribuzione e confrontare con lo stripplot.

plt.figure(figsize=(10,6))
sns.swarmplot(
    data=data,
    x='Giorno',
    y='Soddisfazione',
    hue='Fascia',
    palette='Set1',
    dodge=True,
    size=6
)
plt.title("Swarmplot: soddisfazione clienti per giorno e fascia", fontsize=14)
plt.ylabel("Soddisfazione (1-10)")
plt.xlabel("Giorno")
plt.legend(title="Fascia oraria")
plt.show()


# Esercizio 3
# Combinare uno swarmplot con un boxplot per evidenziare mediana e quartili insieme ai 
# singoli punti, personalizzando colori e dimensioni dei marker.

plt.figure(figsize=(10,6))
# Boxplot sullo sfondo
sns.boxplot(
    data=data,
    x='Giorno',
    y='Soddisfazione',
    hue='Fascia',
    palette='Pastel1',
    linewidth=2,
    fliersize=0,   # nasconde outliers, saranno mostrati nello swarm
    dodge=True
)
# Swarmplot in overlay
sns.swarmplot(
    data=data,
    x='Giorno',
    y='Soddisfazione',
    hue='Fascia',
    palette='Set2',
    dodge=True,
    size=6,
    alpha=0.8
)

# Evitiamo doppia legenda
handles, labels = plt.gca().get_legend_handles_labels()
plt.legend(handles[:3], labels[:3], title="Fascia oraria")
plt.title("Combinazione Swarmplot + Boxplot: soddisfazione clienti", fontsize=14)
plt.ylabel("Soddisfazione (1-10)")
plt.xlabel("Giorno")
plt.show()