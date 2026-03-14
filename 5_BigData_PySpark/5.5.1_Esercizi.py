# Esercizio 1 
# Carica un grande file csv con dusk e confronta i tempi di calcolo della media con thread e process scheduler

import dask.dataframe as dd

def main():
    df = dd.read_csv("vendite_grandi.csv")

    media_threaded = df["importo"].mean().compute(scheduler="threads")
    media_process = df["importo"].mean().compute(scheduler="processes")

    print("Media con thread scheduler:", media_threaded)
    print("Media con process scheduler:", media_process)

if __name__ == "__main__":
    main()

# Esercizio 2
# Creare un client distribuito e monitorare l'esecuzione dei task tramite la dashboard web

from dask.distributed import Client

client = Client()

print(client)

df = dd.read_csv("vendite_grandi.csv")

media = df["importo"].mean().compute()

print("Media:", media)

# Esercizio 3
# Utilizzare persist() su un dataset grande e calcolare diverse statistiche, osservando i miglioramenti di performarmance
# rispetto alla computazione standard

import dask.dataframe as dd

df = dd.read_csv("vendite_grandi.csv")

# persistenza in memoria
df = df.persist()

media = df["importo"].mean().compute()
somma = df["importo"].sum().compute()
std = df["importo"].std().compute()

print("Media:", media)
print("Somma:", somma)
print("Dev std:", std)

# Esercizio 4
# Visualizzare e analizzare il grafo dei task di un'operazione complessa per individuare possibili colli di bottiglia

df = dd.read_csv("vendite_grandi.csv")

operazione = df.groupby("categoria")["importo"].sum()

operazione.visualize(filename="task_graph.png")