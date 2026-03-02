import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

df = pd.DataFrame({
    "giorno": [
        "Lunedì", "Lunedì", "Martedì", "Martedì", "Mercoledì", "Mercoledì",
        "Giovedì", "Giovedì", "Venerdì", "Venerdì", "Sabato", "Sabato", "Domenica", "Domenica"
    ] * 5,
    "soddisfazione": [
        7, 8, 6, 7, 8, 9, 7, 8, 9, 10, 8, 9, 7, 8,
        6, 7, 5, 6, 8, 8, 9, 9, 10, 10, 9, 8, 7, 6,
        5, 6, 7, 8, 6, 7, 8, 9, 9, 8, 8, 7, 6, 5, 7,
        8, 9, 10, 7, 6, 8, 9, 10, 9, 7, 8, 9, 10, 8, 
        7, 6, 5, 7, 8, 9, 9, 10, 9, 8, 7, 8, 10, 7
    ][:70],
    "fascia": [
        "Giovani", "Adulti", "Senior", "Giovani", "Adulti", "Senior", 
        "Giovani", "Adulti", "Senior", "Giovani", "Adulti", "Senior", 
        "Giovani", "Adulti"
    ] * 5
})

# Esempio 1 - stripplot
plt.figure(figsize=(8,5))
sns.stripplot(data=df, x="giorno", y="soddisfazione", hue="fascia",
              dodge=True, jitter=0.2, palette="Set2", size=5)
plt.title("Stripplot della soddisfazione per giorno e fascia")
plt.xlabel("Giorno della settimana")
plt.ylabel("Punteggio di soddisfazione")
plt.show()

# Esempio 2 - swarmplot
plt.figure(figsize=(8,5))
sns.swarmplot(data=df, x="giorno", y="soddisfazione", hue="fascia",
              dodge=True, palette="Set1", size=6)
plt.title("Swarmplot della soddisfazione per giorno e fascia")
plt.xlabel("Giorno della settimana")
plt.ylabel("Punteggio di soddisfazione")
plt.show()

# Esempio 3 - swarmplot combinato a violinplot
plt.figure(figsize=(8,5))
sns.violinplot(data=df, x="giorno", y="soddisfazione", inner=None, 
              palette="coolwarm", cut=0)
sns.swarmplot(data=df, x="giorno", y="soddisfazione", hue="fascia",
              dodge=True, palette="Set2", size=5)
plt.title("Swarmplot combinato a Violinplot")
plt.xlabel("Giorno della settimana")
plt.ylabel("Punteggio di soddisfazione")
plt.show()