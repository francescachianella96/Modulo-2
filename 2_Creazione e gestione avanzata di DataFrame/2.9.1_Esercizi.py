# Esercizio

# Creare DataFrame con 2 milioni di righe (ID, Prodotto, Prezzo, Quantità, Regione, Categoria).

# Ottimizzare tipi e misurare memoria prima/dopo.

# Filtrare righe con ValoreTotale > 500 usando .copy() e calcolare media/somma/max.

# Salvare dataset su CSV e leggere in chunk da 200.000 righe.

# Per ogni chunk creare colonna PrezzoScontato = Prezzo * 0.9 e sommare ValoreTotale; misurare tempo totale di elaborazione e confrontare con il tempo di caricamento intero.

# Debug step-by-step: info(), memoria e descrittive per ogni chunk; identificare colonne convertibili; ottimizzare e salvare in Parquet chunk-per-chunk (usando pyarrow se disponibile), misurare tempi e dimensione finale.

# Creare subset Categoria "A" e Regione "Nord"; misurare memoria/tempo con caricamento totale e con chunking e confrontare efficienza.

import pandas as pd
import numpy as np
import time
import os
from pathlib import Path

OUT = Path("articulated_output")
OUT.mkdir(exist_ok=True)


N = 2_000_000   # numero righe (riduci se ambiente limitato)
CHUNK = 200_000
np.random.seed(42)

# Percorsi file
csv_path = OUT / "sales_2M.csv"
parquet_path = OUT / "sales_2M.parquet"    # file unico (se pyarrow writer disponibile)
parquet_dir_chunks = OUT / "parquet_chunks"  # alternativa: parquet chunk files
parquet_dir_chunks.mkdir(exist_ok=True)


def generate_big_df(n):
    prodotti = [f"P{i}" for i in range(1, 201)]   # 200 prodotti
    regioni = ["Nord", "Sud", "Est", "Ovest"]
    categorie = ["A", "B", "C", "D"]

    df = pd.DataFrame({
        "ID": np.arange(1, n + 1),
        "Prodotto": np.random.choice(prodotti, size=n),
        "Prezzo": np.round(np.random.uniform(1.0, 1000.0, size=n), 2),
        "Quantità": np.random.randint(1, 50, size=n),
        "Regione": np.random.choice(regioni, size=n),
        "Categoria": np.random.choice(categorie, size=n),
    })
    df["ValoreTotale"] = (df["Prezzo"] * df["Quantità"]).round(2)
    return df

print("1) Generazione dataset...")
t0 = time.perf_counter()
df_big = generate_big_df(N)
t_gen = time.perf_counter() - t0
print(f" - Generato {len(df_big)} righe in {t_gen:.2f}s")


def mem_bytes(obj):
    return obj.memory_usage(deep=True).sum()

mem_before = mem_bytes(df_big)
print(f"Memoria prima ottimizzazione: {mem_before / (1024**2):.2f} MB")

# Funzione di ottimizzazione tipi
def optimize_dtypes(df):
    df = df.copy()
    # object -> category per colonne con bassa cardinalità
    for col in ["Prodotto", "Regione", "Categoria"]:
        df[col] = df[col].astype("category")
    # numerici downcast
    df["Quantità"] = pd.to_numeric(df["Quantità"], downcast="unsigned")
    df["Prezzo"] = pd.to_numeric(df["Prezzo"], downcast="float")
    df["ValoreTotale"] = pd.to_numeric(df["ValoreTotale"], downcast="float")
    return df

# Applichiamo ottimizzazione su tutto (per confronto)
t0 = time.perf_counter()
df_opt = optimize_dtypes(df_big)
t_opt = time.perf_counter() - t0
mem_after = mem_bytes(df_opt)
print(f" - Ottimizzazione completata in {t_opt:.2f}s")
print(f"Memoria dopo ottimizzazione: {mem_after / (1024**2):.2f} MB")
print(f"Risparmio memoria: {(mem_before - mem_after) / mem_before * 100:.2f}%")


print("\n3) Filtraggio ValoreTotale > 500")
t0 = time.perf_counter()
subset_high = df_opt[df_opt["ValoreTotale"] > 500].copy()
t_filter = time.perf_counter() - t0
print(f" - Filtrate {len(subset_high)} righe in {t_filter:.2f}s (uso .copy())")
print(f" - Statistiche ValoreTotale: mean={subset_high['ValoreTotale'].mean():.2f}, sum={subset_high['ValoreTotale'].sum():.2f}, max={subset_high['ValoreTotale'].max():.2f}")


print("\n4) Salvataggio CSV (potrebbe occupare spazio)...")
t0 = time.perf_counter()
# per scrivere CSV usiamo df_opt -> convert categories to strings to ensure compatibility
df_opt_to_csv = df_opt.copy()
for c in ["Prodotto", "Regione", "Categoria"]:
    df_opt_to_csv[c] = df_opt_to_csv[c].astype(str)
df_opt_to_csv.to_csv(csv_path, index=False)
t_csv_write = time.perf_counter() - t0
print(f" - CSV salvato in {t_csv_write:.2f}s -> {csv_path} (size: {csv_path.stat().st_size / (1024**2):.2f} MB)")


print("\n5) Elaborazione chunk-by-chunk (chunksize =", CHUNK, ")")
t0 = time.perf_counter()
chunk_reader = pd.read_csv(csv_path, chunksize=CHUNK)
sum_total_valore = 0.0
count_chunks = 0
time_per_chunk = []
for chunk in chunk_reader:
    ct0 = time.perf_counter()
    # ottimizzo chunk dtype (per ridurre uso memoria temporaneo)
    chunk["Prezzo"] = chunk["Prezzo"].astype("float32")
    chunk["Quantità"] = chunk["Quantità"].astype("int32")
    # aggiungo prezzo scontato e calcolo ValoreTotale scontato
    chunk["PrezzoScontato"] = (chunk["Prezzo"] * 0.9).round(2)
    chunk["ValoreTotaleScontato"] = (chunk["PrezzoScontato"] * chunk["Quantità"]).round(2)
    sum_total_valore += chunk["ValoreTotaleScontato"].sum()
    ct = time.perf_counter() - ct0
    time_per_chunk.append(ct)
    count_chunks += 1
    # Debug step: info e descrittive per primo chunk e ogni 2 chunk (configurabile)
    if count_chunks == 1 or count_chunks % 2 == 0:
        print(f"  chunk {count_chunks}: rows={len(chunk)}, memory={chunk.memory_usage(deep=True).sum() / (1024**2):.2f} MB, processing_time={ct:.3f}s")
        # statistiche descrittive limitate
        print("   Prezzo describe (head):", chunk["Prezzo"].describe().to_dict())
print(f" - Elaborazione chunk totale completata in {time.perf_counter() - t0:.2f}s")
print(f" - Sum ValoreTotaleScontato across chunks: {sum_total_valore:.2f}")
avg_chunk_time = np.mean(time_per_chunk)
print(f" - Chunk count: {count_chunks}, avg chunk processing time: {avg_chunk_time:.3f}s")


print("\n6) Confronto: caricamento intero vs chunking")
t0 = time.perf_counter()
df_full_loaded = pd.read_csv(csv_path)
# applico stessa elaborazione su dataframe intero
df_full_loaded["Prezzo"] = df_full_loaded["Prezzo"].astype("float32")
df_full_loaded["Quantità"] = df_full_loaded["Quantità"].astype("int32")
df_full_loaded["PrezzoScontato"] = (df_full_loaded["Prezzo"] * 0.9).round(2)
df_full_loaded["ValoreTotaleScontato"] = (df_full_loaded["PrezzoScontato"] * df_full_loaded["Quantità"]).round(2)
sum_full = df_full_loaded["ValoreTotaleScontato"].sum()
t_full_process = time.perf_counter() - t0
print(f" - Intero: tempo totale {t_full_process:.2f}s, sum ValoreTotaleScontato={sum_full:.2f}")
print(f" - Chunking: tempo totale (somma dei chunk processing) approx {sum(time_per_chunk):.2f}s (più I/O), sum={sum_total_valore:.2f}")
# Nota: chunking evita picco memoria ma può avere overhead I/O; i tempi dipendono dall'I/O e CPU


print("\n7) Debug dettagliato e identificazione colonne convertibili (primo chunk di esempio)")
reader = pd.read_csv(csv_path, chunksize=CHUNK)
first_chunk = next(reader)
print("First chunk info():")
first_chunk.info()
print("First chunk memory (MB):", first_chunk.memory_usage(deep=True).sum() / (1024**2))
print("Colonne uniche counts (per valutare category suitability):")
for c in ["Prodotto", "Regione", "Categoria"]:
    print(f" - {c}: nunique={first_chunk[c].nunique()} / rows={len(first_chunk)} -> convertibile a category? {'Yes' if first_chunk[c].nunique() < 0.5 * len(first_chunk) else 'Maybe'}")


print("\n8) Salvataggio Parquet chunk-per-chunk")
# use_pyarrow = False
# try:
#     import pyarrow as pa
#     import pyarrow.parquet as pq
#     use_pyarrow = True
#     print("pyarrow disponibile: usare ParquetWriter per file unico.")
# except Exception:
#     print("pyarrow non disponibile: salveremo chunk singoli in directory parquet_chunks/")

# parquet_file_final = parquet_path
# if use_pyarrow:
#     if parquet_file_final.exists():
#         parquet_file_final.unlink()
#     writer = None
#     t0 = time.perf_counter()
#     reader = pd.read_csv(csv_path, chunksize=CHUNK)
#     for i, chunk in enumerate(reader):
#         chunk = optimize_dtypes(chunk)
#         table = pa.Table.from_pandas(chunk, preserve_index=False)
#         if writer is None:
#             writer = pq.ParquetWriter(str(parquet_file_final), table.schema, compression="snappy")
#         writer.write_table(table)
#         if (i+1) % 5 == 0:
#             print(f"  written {i+1} chunks...")
#     if writer is not None:
#         writer.close()
#     parquet_write_time = time.perf_counter() - t0
#     print(f"Parquet file single written in {parquet_write_time:.2f}s -> {parquet_file_final} (size {parquet_file_final.stat().st_size / (1024**2):.2f} MB)")
# else:
#     t0 = time.perf_counter()
#     reader = pd.read_csv(csv_path, chunksize=CHUNK)
#     for i, chunk in enumerate(reader):
#         chunk = optimize_dtypes(chunk)
#         p = parquet_dir_chunks / f"part_{i:04d}.parquet"
#         try:
#             chunk.to_parquet(p, index=False)
#         except Exception as e:
#             chunk.to_pickle(str(p) + ".pkl")
#         if (i+1) % 5 == 0:
#             print(f"  saved chunk file {i+1}")
#     parquet_write_time = time.perf_counter() - t0
#     print(f"Parquet chunks written in {parquet_write_time:.2f}s to {parquet_dir_chunks}")

# print("\n9) Subset Categoria 'A' e Regione 'Nord' - confronto memoria/tempo")

# # Approccio A: caricamento totale (già abbiamo df_opt)
# t0 = time.perf_counter()
# subset_total = df_opt[(df_opt["Categoria"] == "A") & (df_opt["Regione"] == "Nord")]
# t_total_subset_time = time.perf_counter() - t0
# mem_subset_total = mem_bytes(subset_total)
# print(f" - Full load: subset rows={len(subset_total)}, time={t_total_subset_time:.3f}s, mem={mem_subset_total / (1024**2):.2f} MB")

# # Approccio B: chunking, leggere CSV e filtrare ad ogni chunk
# t0 = time.perf_counter()
# count_rows = 0
# mem_peak = 0
# reader = pd.read_csv(csv_path, chunksize=CHUNK)
# for chunk in reader:
#     # ottimizzazione minima sul chunk
#     chunk["Categoria"] = chunk["Categoria"].astype("category")
#     chunk["Regione"] = chunk["Regione"].astype("category")
#     f = chunk[(chunk["Categoria"] == "A") & (chunk["Regione"] == "Nord")]
#     count_rows += len(f)
#     mem_chunk = chunk.memory_usage(deep=True).sum()
#     mem_peak = max(mem_peak, mem_chunk)
# t_chunking_time = time.perf_counter() - t0
# print(f" - Chunking: found rows={count_rows}, time={t_chunking_time:.3f}s, peak_chunk_mem={mem_peak / (1024**2):.2f} MB")

# # Efficienza: confronto
# print("\nConfronto efficienza:")
# print(f" - Full load time: {t_total_subset_time:.3f}s, memory for subset: {mem_subset_total / (1024**2):.2f} MB")
# print(f" - Chunking time: {t_chunking_time:.3f}s, peak chunk mem: {mem_peak / (1024**2):.2f} MB")
# print("Nota: chunking riduce il picco di memoria necessario; il tempo può essere simile o leggermente più alto per overhead I/O.")

# print("\nSCRIPT COMPLETATO. Output directory:", OUT.resolve())