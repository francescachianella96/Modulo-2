import pandas as pd 
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv(r"C:\Users\chian\Desktop\Programmi Python\Modulo-2\3_Matplotlib_avanzato\listings.csv")

df.info()

# boxplot per costo affitti 

plt.figure(figsize=(8,5))
sns.boxplot(x="room_type", y="price", data=df, palette="viridis")
plt.title("Distribuzione dei prezzi per tipo di alloggio")
plt.xlabel("Tipo di alloggio")
plt.ylabel("Prezzo in dollari")
plt.show()

# scatterplot con mappa geospaziale

plt.figure(figsize=(8,6))
sns.scatterplot(x="longitude", y="latitude", hue="neighbourhood_group", data=df.sample(5000), alpha=0.5, s=30)

plt.title("Distribuzione geospaziale degli annunci Airbnb a NYC")
plt.xlabel("Longitudine")
plt.ylabel("Latitudine")
plt.legend(title="Borough", loc="upper right")
plt.show()

# scatterplot con regressione per verificare relazione tra n recensioni e prezzo

plt.figure(figsize=(8,5))
sns.regplot(x="number_of_reviews", y="price", data=df[df["number_of_reviews"] < 200], 
            scatter_kws={"alpha": 0.5, "s":30}, line_kws={"color":"red"})

plt.title("Relazione tra numero di recensioni e prezzo")
plt.xlabel("numero di recensioni")
plt.ylabel("Prezzo in dollari")
plt.show()