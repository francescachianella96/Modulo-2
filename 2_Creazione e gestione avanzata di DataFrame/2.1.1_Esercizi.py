# Esercizio 1
# Consegna: Input: un file transactions.csv con colonne date, product_id, qty, price.
# Compito: leggere il CSV (parse_dates=["date"]), assicurarti che product_id sia category, calcolare revenue = qty * price e stampare le 5 righe con revenue più alte.
# Output richiesto: script Python + print del risultato.

import pandas as pd
from pathlib import Path

# Percorso del CSV (modifica se necessario)
DATA_PATH = Path("transactions.csv")

def main():
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"{DATA_PATH} non trovato. Metti il file nello stesso folder o modifica DATA_PATH.")
    # Leggiamo con parse_dates
    df = pd.read_csv(DATA_PATH, parse_dates=["date"])
    # Ottimizziamo product_id come category
    df["product_id"] = df["product_id"].astype("category")
    # Calcoliamo revenue
    df["revenue"] = df["qty"] * df["price"]
    # Selezioniamo le 5 righe con revenue più alte
    top5 = df.nlargest(5, "revenue")
    print("\n=== Top 5 righe per revenue ===")
    print(top5.to_string(index=False))
    # Salviamo anche il risultato per eventuale screenshot
    top5.to_csv("ex1_top5.csv", index=False)
    print("\nRisultato salvato in ex1_top5.csv")

if __name__ == "__main__":
    main()


# Esercizio 2
# Consegna: Input: sales_*.csv (più file mensili), stores.jsonl (store meta), tabella promotions in SQLite.
# Compito: leggere tutti i CSV in streaming (chunksize), unirli ai metadata JSON e alla tabella SQL, ottimizzare tipi, e calcolare vendite mensili per region.
# Output richiesto: CSV aggregato monthly_region_sales.csv + breve nota su scelte dtype e imputazioni.

import pandas as pd
import sqlite3
import glob
import json
from pathlib import Path

OUT_CSV = Path("monthly_region_sales.csv")
NOTE_FILE = Path("ex2_note.txt")
SALES_GLOB = "sales_*.csv"   # pattern per i file mensili
STORES_JSONL = "stores.jsonl"
PROMO_DB = "promotions.db"   # SQLite con tabella promotions(store_id, product_id, promo_pct,...)

# Scelte dtype per memoria
DTYPE_SUGGESTED = {
    "store_id": "int32",
    "product_id": "category",
    "qty": "int32",
    "price": "float32"
}

def main():
    # Carico metadata stores
    stores = pd.read_json(STORES_JSONL, lines=True)
    # Apro connessione sqlite (solo lettura)
    conn = sqlite3.connect(PROMO_DB)
    # Leggo promozioni in memoria (assumo tabella non enorme)
    promos = pd.read_sql_query("SELECT * FROM promotions", conn)
    conn.close()

    # Lista file sales
    files = sorted(glob.glob(SALES_GLOB))
    if not files:
        raise FileNotFoundError("Nessun file sales_*.csv trovato nel folder corrente.")
    chunks = []
    for fpath in files:
        # Streaming: chunksize per risparmiare memoria
        for chunk in pd.read_csv(fpath, parse_dates=["date"], dtype={k:v for k,v in DTYPE_SUGGESTED.items() if k!="price"}, chunksize=10000):
            # price può essere float, lo convertiamo qui per sicurezza
            if "price" in chunk.columns:
                chunk["price"] = chunk["price"].astype("float32")
            # Merge con metadata stores
            chunk = chunk.merge(stores, on="store_id", how="left")
            # Merge con promozioni (left join su store_id + product_id se esistono)
            chunk = chunk.merge(promos, on=["store_id","product_id"], how="left")
            # Imputazioni e calcoli
            # promo_pct missing -> 0.0 (nessuna promozione)
            if "promo_pct" in chunk.columns:
                chunk["promo_pct"] = chunk["promo_pct"].fillna(0.0).astype("float32")
            else:
                chunk["promo_pct"] = 0.0
            # Calcolo revenue (applico sconto percentuale se presente)
            chunk["revenue"] = chunk["qty"].astype("float32") * chunk["price"].astype("float32") * (1 - chunk["promo_pct"])
            # Keep only columns needed for aggregation
            chunks.append(chunk[["date","region","revenue"]])

    # Concateno e aggrego
    df_all = pd.concat(chunks, ignore_index=True)
    # Converto a periodo mensile
    df_all["month"] = df_all["date"].dt.to_period("M").astype(str)
    monthly = df_all.groupby(["month","region"], observed=True, sort=False)["revenue"].sum().reset_index()
    monthly.to_csv(OUT_CSV, index=False)
    print(f"Aggregato mensile salvato in: {OUT_CSV}")

    # Nota sulle scelte dtype e imputazioni
    note = (
        "Scelte principali:\n"
        "- Dtype: store_id -> int32; product_id -> category; qty -> int32; price -> float32 (riduce memoria).\n"
        "- Imputazioni: promo_pct mancanti -> 0.0 (nessuna promozione); se region mancante, si può imputare 'Unknown' manualmente.\n"
        "- Streaming: lettura con chunksize per limitare uso memoria sui file sales_*.csv.\n"
        "- Ho caricato la tabella promotions in memoria assumendo che sia relativamente piccola; se grande, filtrare per periodi rilevanti o usare join su DB.\n"
    )
    NOTE_FILE.write_text(note)
    print("\nNota sulle scelte salvata in ex2_note.txt")

if __name__ == "__main__":
    main()


# Esercizio 3
# Consegna: Input: dataset reale con CSV grandi, JSON annidati clienti, DB SQL con prezzi e promozioni.
# Compito: costruire una pipeline che: legge le sorgenti, normalizza JSON annidati, unisce tutto, applica best-practice (usecols, dtype, parse_dates, downcast, category), identifica e gestisce valori mancanti, salva risultato pulito clean_data.csv e salva mapping categorie in file (pickle). Documenta ogni passaggio.
# Output richiesto: notebook eseguibile, clean_data.csv, cartella artifacts/ con mapping, e README che spiega le assunzioni.

# Di seguito trovi due cose utili:
# uno script Python (eseguibile) che implementa la pipeline e crea clean_data.csv, la cartella artifacts/ e il file di mapping (artifacts/mappings.pkl) e un README.
# un breve snippet che genera anche un file notebook .ipynb (minimale) se desideri un notebook eseguibile.
# Salva lo script come ex3_pipeline.py ed eseguilo (es. python ex3_pipeline.py). Lo script assume i file: big_sales.csv, customers.jsonl, prices_promos.db (SQLite). Se non li hai, modifica i percorsi.

import pandas as pd
import sqlite3
import json
import pickle
from pathlib import Path

# Configurazioni / percorsi (modifica secondo i tuoi file)
SALES_CSV = Path("big_sales.csv")      # CSV grande (più colonne possibile)
CUSTOMERS_JSONL = Path("customers.jsonl")  # JSONL con oggetti annidati
DB_PATH = Path("prices_promos.db")     # sqlite con tabelle prices, promotions
OUT_CLEAN = Path("clean_data.csv")
ARTIFACTS_DIR = Path("artifacts")
MAPPINGS_FILE = ARTIFACTS_DIR / "mappings.pkl"
README_FILE = Path("exercise3_README.md")
NOTE_USECOLS = ["date","store_id","product_id","qty","price"]  # esempio: usa solo colonne necessarie

def downcast_numeric(df):
    """Downcast numerics where possibile per risparmio memoria."""
    for c in df.select_dtypes(include=["int64"]).columns:
        df[c] = pd.to_numeric(df[c], downcast="integer")
    for c in df.select_dtypes(include=["float64"]).columns:
        df[c] = pd.to_numeric(df[c], downcast="float")
    return df

def load_sales():
    # Uso usecols, parse_dates e dtype per memoria
    usecols = NOTE_USECOLS
    dtype = {
        "store_id": "int32",
        "product_id": "category",
        "qty": "int32",
        # price verrà letto come float32
    }
    df = pd.read_csv(SALES_CSV, usecols=usecols, parse_dates=["date"], dtype={"store_id":"int32","product_id":"category","qty":"int32"})
    # assicurare price float32
    df["price"] = df["price"].astype("float32")
    df = downcast_numeric(df)
    return df

def load_customers_and_normalize():
    # Carico JSONL e normalizzo campo annidato
    cust = pd.read_json(CUSTOMERS_JSONL, lines=True)
    # json_normalize per espandere campi annidati
    cust_norm = pd.json_normalize(cust.to_dict(orient="records"))
    return cust_norm

def load_sql_tables():
    conn = sqlite3.connect(DB_PATH)
    prices = pd.read_sql_query("SELECT * FROM prices", conn)         # colonne: product_id, price
    promos = pd.read_sql_query("SELECT * FROM promotions", conn)     # colonne: product_id, promo_pct
    conn.close()
    return prices, promos

def handle_missing_and_merge(df_sales, prices, promos, cust_norm):
    # Merge prices e promozioni sui product_id
    df = df_sales.merge(prices, on="product_id", how="left", suffixes=("","_price_ref"))
    df = df.merge(promos, on="product_id", how="left")
    # Normalizziamo promo missing -> 0.0
    df["promo_pct"] = df["promo_pct"].fillna(0.0).astype("float32")
    # Se price manca, proviamo a usare price dalla tabella prices (price_price_ref), già in merge:
    # se ancora missing, imputiamo con median
    if "price_price_ref" in df.columns:
        df["price"] = df["price"].fillna(df["price_price_ref"])
    df["price"] = df["price"].fillna(df["price"].median())
    # Calcolo revenue
    df["revenue"] = df["qty"].astype("float32") * df["price"].astype("float32") * (1 - df["promo_pct"])
    # Gestione valori mancanti per region o store: se mancano, segnaliamo 'Unknown'
    if "region" in df.columns:
        df["region"] = df["region"].fillna("Unknown")
    # Unisco (se rilevante) dati clienti normalizzati: esempio left join su customer_id se presente
    if "customer_id" in df.columns and "customer_id" in cust_norm.columns:
        df = df.merge(cust_norm, on="customer_id", how="left")
    # Ottimizzo tipi finali: trasformo stringhe con cardinalità bassa in category
    for col in df.select_dtypes(include="object").columns:
        nunique = df[col].nunique(dropna=True)
        if nunique < 0.5 * len(df):  # heuristica: se meno del 50% di valori unici, conviene category
            df[col] = df[col].astype("category")
    df = downcast_numeric(df)
    return df

def save_artifacts_and_readme(df_clean):
    ARTIFACTS_DIR.mkdir(parents=True, exist_ok=True)
    # Mapping category -> valori (esempio per product_id e per eventuali altre category)
    mappings = {}
    for col in df_clean.select_dtypes(include="category").columns:
        mappings[col] = list(df_clean[col].cat.categories)
    # Salvo mapping
    with open(MAPPINGS_FILE, "wb") as f:
        pickle.dump(mappings, f)
    # Salvo clean_data.csv
    df_clean.to_csv(OUT_CLEAN, index=False)
    # README
    readme = (
        "README - Esercizio 3\n\n"
        "Assunzioni e passaggi:\n"
        "- Uso di usecols per leggere solo le colonne necessarie per ridurre IO.\n"
        "- parse_dates per colonne data (es. 'date').\n"
        "- Dtype espliciti (store_id int32, product_id category, qty int32, price float32).\n"
        "- Normalizzazione JSON annidati con pd.json_normalize per trasformare strutture nested.\n"
        "- Merge con tabelle SQL (prices, promotions). Promo missing -> 0.0; price missing -> price_ref o median.\n"
        "- Downcast numerici per risparmio memoria.\n"
        "- Conversione di colonne stringa a 'category' quando ha senso (bassa cardinalità).\n"
        "- Output: clean_data.csv, artifacts/mappings.pkl (mappatura delle categorie), questo README.\n"
    )
    README_FILE.write_text(readme)
    print(f"Salvati: {OUT_CLEAN}, {MAPPINGS_FILE}, {README_FILE}")

def main():
    print("1) Caricamento sales...")
    df_sales = load_sales()
    print("rows sales:", len(df_sales))
    print("2) Caricamento customers e normalizzazione...")
    cust_norm = load_customers_and_normalize()
    print("customers normalizzati:", len(cust_norm))
    print("3) Caricamento tabelle SQL (prices/promos)...")
    prices, promos = load_sql_tables()
    print("prices rows:", len(prices), "promos rows:", len(promos))
    print("4) Merge e gestione missing...")
    df_clean = handle_missing_and_merge(df_sales, prices, promos, cust_norm)
    print("df_clean rows:", len(df_clean))
    print("5) Salvataggio artefatti...")
    save_artifacts_and_readme(df_clean)
    print("Pipeline completata.")

if __name__ == "__main__":
    main()