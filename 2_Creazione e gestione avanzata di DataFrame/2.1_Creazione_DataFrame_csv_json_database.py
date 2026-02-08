# Esempio 1 - Lettura e scrittura semplice

import pandas as pd
import sqlite3
import json


data = [
  {"store_id":"S1","product":"P1","date":"2023-01-01","qty":10},
  {"store_id":"S2","product":"P2","date":"2023-01-02","qty":5},
  {"store_id":"S1","product":"P1","date":"2023-01-08","qty":7}
]
df = pd.DataFrame(data)

# 2) salvataggi
df.to_csv("sales.csv", index=False)
df.to_json("sales.jsonl", orient="records", lines=True)

conn = sqlite3.connect("example.db")
df.to_sql("sales", conn, if_exists="replace", index=False)

# 3) letture con best-practice
df_csv = pd.read_csv("sales.csv", parse_dates=["date"], dtype={"store_id":"category","product":"category"})
df_json = pd.read_json("sales.jsonl", orient="records", lines=True)
df_sql = pd.read_sql_query("SELECT store_id, product, date, qty FROM sales", conn, parse_dates=["date"])

# Esempio 2 - Lettura grandi file e normalizzazione json

# CSV grande: simuliamo con lo stesso file ma mostriamo la logica
chunks = pd.read_csv("sales.csv", parse_dates=["date"], chunksize=1000, usecols=["store_id","product","date","qty"])
agg_list = []
for chunk in chunks:
    chunk["store_id"] = chunk["store_id"].astype("category")
    chunk["qty"] = pd.to_numeric(chunk["qty"], downcast="integer")
    agg_list.append(chunk.groupby(["store_id","product"])["qty"].sum().reset_index())

agg = pd.concat(agg_list).groupby(["store_id","product"])["qty"].sum().reset_index()

# JSON annidato: esempio
with open("stores_nested.jsonl","w") as f:
    f.write(json.dumps({"store_id":"S1","meta":{"city":"Roma","cap":"00100"}}) + "\n")

# leggere e normalizzare
records = [json.loads(line) for line in open("stores_nested.jsonl")]
df_stores = pd.json_normalize(records)

#Esempio 3 - leggere e unire db da diverse fonti

# leggiamo i dati (leggi esempio 1 per i file creati)
df_sales = pd.read_csv("sales.csv", parse_dates=["date"], dtype={"store_id":"category","product":"category"})
df_stores = pd.read_json("stores.jsonl", orient="records", lines=True)  # contiene store_id, region
conn = sqlite3.connect("example.db")
df_promo = pd.read_sql_query("SELECT store_id, promo_flag FROM promotions", conn)

# join
df = df_sales.merge(df_stores, on="store_id", how="left")
df = df.merge(df_promo, on="store_id", how="left")

# pulizia e aggregazione
df["promo_flag"] = df["promo_flag"].fillna(0).astype("int8")
df_group = df.groupby(["region"]).agg(total_qty=("qty","sum"), promo_sales=("qty", lambda x: x[df["promo_flag"]==1].sum()))