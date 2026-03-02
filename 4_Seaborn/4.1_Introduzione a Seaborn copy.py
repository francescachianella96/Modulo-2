import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

# seaborn contiene dei dati già pronti 
df = sns.load_dataset("tips")

# creazione di scatter plot con regressione lineare
# la funzione lmplot calcola in automatico la linea di regressione, grazie al parametro hue
sns.lmplot(x="total_bill", y="tip", hue="sex", data=df, height=6, aspect=1.2)
plt.title("Relazione tra conto totale e mancia con regressione per sesso")
plt.show()

# creazione di una heatmap di correlazione
corr = df.corr(numeric_only=True)
sns.heatmap(corr, annot=True, cmap="coolwarm", center=0)
plt.title("Matrice di correlazione per le variabili numeriche")
plt.show()