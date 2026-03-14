import dask.dataframe as dd

def main ():
    df = dd.read_csv("vendite_grandi.csv")

    media_threaded = df["importo"].mean().compute(scheduler="threads")
    media_process = df["importo"].mean().compute(scheduler="processes")

    print ("Media con thread scheduler:", media_threaded)
    print ("Media con process scheduler:", media_process)

if __name__ =="__main__":
    main()

# esempio 2

from dask.distributed import Client

def main ():
    client = Client()

    df = dd.read_csv("transazioni.csv")

    somma = df["totale"].sum().compute()

    print("Somma totale:", somma)

    client.close()

if __name__ =="__main__":
    main()

# esempio 3 

def main ():
    client = Client()

    df = dd.read_csv("bigdata.csv")
    df = df.persist()
    media = df["valore"].mean().compute
    somma = df["valore"].sum().compute

    print("Media:", media, "Somma:", somma)
    client.close()


if __name__ =="__main__":
    main()