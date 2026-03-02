import seaborn as sns
import matplotlib.pyplot as plt

flights = sns.load_dataset("flights")

flights_pivot = flights.pivot(index="month", columns="year", values="passengers")

plt.figure(figsize=(10,6))

sns.heatmap(flights_pivot, annot=True, fmt="d", cmap="YlGnBu")
plt.title("Heatmap passeggeri aerei per anno e mese")
plt.show()

plt.figure(figsize=(8,5))

sns.regplot(x="year", y="passengers", data=flights.groupby("year")["passengers"].sum().reset_index())
plt.title("Trend annuale dei passeggeri - regressione")
plt.show()

plt.figure(figsize=(12,6))

sns.lineplot(data=flights, x="year", y="passengers", hue="month", palette="tab10")
plt.title("Andamento dei passeggeri per mese e nel tempo")
plt.legend(bbox_to_anchor=(1.05, 1), loc="upper left")
plt.show()

# Esercizio 1
# Creare una heatmap dei passeggeri per anno e mese, utilizzando annotazioni e palette personalizzate.

# Caricamento dataset
flights = sns.load_dataset("flights")
# Pivot per heatmap
flights_pivot = flights.pivot(index="month", columns="year", values="passengers")

plt.figure(figsize=(12,6))
sns.heatmap(flights_pivot, annot=True, fmt="d", cmap="YlGnBu")
plt.title("Heatmap dei passeggeri per mese e anno")
plt.ylabel("Mese")
plt.xlabel("Anno")
plt.show()


# Esercizio 2
# Realizzare un lineplot multiplo dove ogni linea rappresenta un mese specifico, confrontando l’andamento tra anni.

plt.figure(figsize=(12,6))
sns.lineplot(data=flights, x="year", y="passengers", hue="month", palette="tab20", marker="o")
plt.title("Andamento passeggeri per mese negli anni")
plt.xlabel("Anno")
plt.ylabel("Numero di passeggeri")
plt.legend(bbox_to_anchor=(1.05, 1), loc=2)  # legenda fuori dal plot
plt.show()


# Esercizio 3
# Applicare una regressione lineare per analizzare il trend annuale dei passeggeri aggregati e visualizzarlo con Seaborn.

# Aggregazione per anno
annual_passengers = flights.groupby("year")["passengers"].sum().reset_index()

plt.figure(figsize=(10,6))
sns.regplot(data=annual_passengers, x="year", y="passengers", ci=95, scatter_kws={"s":80}, line_kws={"color":"red"})
plt.title("Trend annuale dei passeggeri con regressione lineare")
plt.xlabel("Anno")
plt.ylabel("Totale passeggeri")
plt.show()