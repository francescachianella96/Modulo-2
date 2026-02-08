import pandas as pd
import numpy as np

# creazione df, ottimizzazione di tipi e filtraggio subset per analisi

prodotti = pd.DataFrame({
    "ProdottoID": np.arange(1,11),
    "Categoria": np.random.choice(["A", "B", "C"], 10),
    "PrezzoUnitario": np.random.rand(10)*100
})

# prodotti.to_json("prodotti.json", orient="records")

clienti = pd.DataFrame({
    "ClienteID": np.arange(1,21),
    "Nome": ["Cliente_"+str(i) for i in range (1,21)],
    "Segmento": np.random.choice(["Premium", "Standard"], 20)
})

# clienti.to_csv("clienti.csv", index= False)

ordini = pd.DataFrame({
    "OrdineID": np.arange(1,51),
    "ClienteID": np.random.randint(1,21, 50),
    "ProdottoID": np.random.randint(1,21, 50),
    "Quantità": np.random.randint(1,5, 50),

})

# ordini.to_csv("ordini.csv", index= False)

# lettura di tutti i file precedentemene salvati

df_prodotti = pd.read_json("prodotti.json")
df_clienti = pd.read_csv("clienti.csv")
df_ordini = pd.read_csv("ordini.csv")

# merge dei 3 dataframe

df = df_ordini.merge(df_prodotti, on="ProdottoID", how="left").merge(df_clienti, on="ClienteID", how="left")

# ottimizzazione tipi di dati 
df["Categoria"] = df["Categoria"].astype("category")
df["Segmento"] = df["Segmento"].astype("category")
df["Quantità"] = df["Quantità"].astype("int16")

# operazioni vettoriali
df["ValoreTotale"] = df["PrezzoUnitario"] * df["Quantità"]

# subset con query
subset = df.query("Segmento=='Premium' and ValoreTotale>50").copy()

# creazione multindex
df.set_index(["Categoria", "ClienteID"], inplace=True)

# aggregazioni gerarchiche
report = df.groupby(level=["Categoria", "ClienteID"]).agg(
    totale_vendite=pd.NamedAgg(column="ValoreTotale", aggfunc="sum"),
    media_quantità = pd.NamedAgg(column="Quantità", aggfunc="mean"),
    numero_ordini = pd.NamedAgg(column="OrdineID", aggfunc="count"),
)

# resent dell'indice per lettura più semplice
report = report.reset_index()

# combinare più dataset in unico df e calcolare le stastistiche aggregate

ordini_gen = df.sample(10, random_state=1).reset_index()
ordini_feb = df.sample(8, random_state=2).reset_index()
ordini_mar = df.sample(12, random_state=3).reset_index()

ordini_totali = pd.concat([ordini_gen, ordini_feb, ordini_mar], ignore_index=True)

ordini_totali = ordini_totali.merge(df_clienti, on="ClienteID", how="left")

metrics = ordini_totali.groupby("ClienteID").agg(
    spend_totale=pd.NamedAgg(column="ValoreTotale", aggfunc="sum"),
    ordini_totali = pd.NamedAgg(column="OrdineID", aggfunc="count"),
)

# leggere in ordine di chuck e calcolare il valore totale (somma progressiva)

totale_valore = 0

for chunck in pd.read_csv("ordini.csv", chunksize=10):
    chunck = chunck.merge(df_prodotti, on="ProdottoID", how="left")
    chunck["ValoreTotale"] = chunck["PrezzoUnitario"] * chunck["Quantità"]
    totale_valore += chunck["ValoreTotale"].sum()

print(totale_valore)