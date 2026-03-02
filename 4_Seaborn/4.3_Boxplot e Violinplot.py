import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

# creazione del df di partenza
np.random.seed(42)
giorni = ["Lun", "Mar", "Mer", "Gio", "Ven"]
fasce = ["Mattina", "Pomeriggio", "Sera"]
data = {
    "giorno": np.random.choice(giorni, 300),
    "fascia": np.random.choice(fasce, 300),
    "soddisfazione": np.concatenate([
        np.random.normal(7, 1, 100),
        np.random.normal(5, 1.5, 100),
        np.random.normal(6, 0.8, 100)
    ])
}
df = pd.DataFrame(data)

plt.figure(figsize=(8,5))
# creazione del boxplot, suddividendo il grafico per fascia grazie ad hue
# con fliersize=5 settiamo la dimensione dei punti outlier
sns.boxplot(data=df, x="giorno", y="soddisfazione", hue="fascia",
            palette="Set2", linewidth=2, fliersize=5)
plt.title("Boxplot personalizzato della soddisfazione per giorno e fascia")
plt.xlabel("Giorno della settimana")
plt.ylabel("Punteggio di soddisfazione")
plt.show()

plt.figure(figsize=(8,5))
# dividiamo sempre il tutto con hue
# con split=True dividerà il grafico mostrando le distribuzioni delle due categorie nella stessa area
# con inner="quartile" mostriamo anche i qartili, andando ad integrare le funzioni del boxplot
sns.violinplot(data=df, x="giorno", y="soddisfazione", hue="fascia",
               split=True, inner="quartile", palette="Pastel1")
plt.title("Violinplot avanzato della soddisfazione per giorno e fascia")
plt.xlabel("Giorno della settimana")
plt.ylabel("Punteggio di soddisfazione")
plt.show()

plt.figure(figsize=(10,6))
# possiamo anche fare un confronto tra categorie scegliendo i valori da mostrare sull'asse x e y
# split=False mostra le varie distribuzioni separate, ideale con tenti dati
# inner="stick" è molto utile per piccole distribuzioni perché mostra tutti i punti dei dati
sns.violinplot(data=df, x="fascia", y="soddisfazione", hue="giorno",
               split=False, inner="stick", palette="Set3")
plt.title("Confronto tra fasce orarie per giorno (Violinplot)")
plt.xlabel("Fascia oraria")
plt.ylabel("Punteggio di soddisfazione")
plt.legend(title="Giorno")
plt.show()

# combinazione di violinplot e boxplot nello stesso grafico, con personalizzazione grafiche
plt.figure(figsize=(8,5))
sns.violinplot(data=df, x="giorno", y="soddisfazione", inner=None,
               palette="coolwarm", cut=0)
sns.boxplot(data=df, x="giorno", y="soddisfazione", width=0.1,
            palette="Set2", showcaps=True, boxprops={'facecolor':'none'})
plt.title("Boxplot sovrapposto a violinplot")
plt.show()