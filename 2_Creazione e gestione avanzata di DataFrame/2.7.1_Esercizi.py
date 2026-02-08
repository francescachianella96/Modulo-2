# Esercizio 1 - I/O benchmarking e subset
# Salva questo file come io_benchmarks.py ed esegui: python io_benchmarks.py

import pandas as pd
import numpy as np
import time
from pathlib import Path
import sys

OUT_DIR = Path("io_bench_output")
OUT_DIR.mkdir(parents=True, exist_ok=True)

# 1) Creare DataFrame con 500.000 righe
#    Salvare in CSV, Parquet, Feather e HDF5
#    Misurare i tempi di lettura per ciascun formato e confrontarli

def generate_dataset(n_rows=500_000, seed=42):
    np.random.seed(seed)
    prodotti = [f"P{i}" for i in range(1, 51)]   # 50 prodotti
    regioni = ["Nord", "Sud", "Est", "Ovest"]
    df = pd.DataFrame({
        "vendite": np.random.randint(1, 20, size=n_rows),
        "prodotto": np.random.choice(prodotti, size=n_rows),
        "regione": np.random.choice(regioni, size=n_rows),
        "prezzo": np.round(np.random.uniform(5.0, 500.0, size=n_rows), 2)
    })
    df["revenue"] = (df["vendite"] * df["prezzo"]).round(2)
    return df

print("Generazione dataset (500k righe)...")
df = generate_dataset()
print("Dataset generato: righe =", len(df))

# percorsi
csv_path = OUT_DIR / "sales_500k.csv"
parquet_path = OUT_DIR / "sales_500k.parquet"
feather_path = OUT_DIR / "sales_500k.feather"
hdf_path = OUT_DIR / "sales_500k.h5"

write_times = {}

# write CSV
t0 = time.perf_counter()
df.to_csv(csv_path, index=False)
write_times["csv_write_s"] = time.perf_counter() - t0
print(f"Wrote CSV -> {csv_path} in {write_times['csv_write_s']:.3f}s")

# write Parquet (pyarrow preferred)
try:
    t0 = time.perf_counter()
    df.to_parquet(parquet_path, index=False)
    write_times["parquet_write_s"] = time.perf_counter() - t0
    print(f"Wrote Parquet -> {parquet_path} in {write_times['parquet_write_s']:.3f}s")
except Exception as e:
    write_times["parquet_write_s"] = None
    print("Parquet write failed:", e)

# write Feather
try:
    t0 = time.perf_counter()
    df.reset_index(drop=True).to_feather(feather_path)
    write_times["feather_write_s"] = time.perf_counter() - t0
    print(f"Wrote Feather -> {feather_path} in {write_times['feather_write_s']:.3f}s")
except Exception as e:
    write_times["feather_write_s"] = None
    print("Feather write failed:", e)

# write HDF5 (pytables, format='table' per query/slicing)
try:
    t0 = time.perf_counter()
    df.to_hdf(hdf_path, key="all", mode="w", format="table", complevel=4, complib="zlib")
    write_times["hdf5_write_s"] = time.perf_counter() - t0
    print(f"Wrote HDF5 -> {hdf_path} in {write_times['hdf5_write_s']:.3f}s")
except Exception as e:
    write_times["hdf5_write_s"] = None
    print("HDF5 write failed:", e)

# Misura tempi di lettura (full reads)
def time_read_readable(label, func):
    t0 = time.perf_counter()
    obj = func()
    t = time.perf_counter() - t0
    size = len(obj) if hasattr(obj, "__len__") else "?"
    print(f"Read {label}: {t:.3f}s, rows={size}")
    return t, obj

print("\n--- Letture complete - misurazioni ---")
read_times = {}
# CSV
t, _ = time_read_readable("CSV", lambda: pd.read_csv(csv_path))
read_times["csv_read_s"] = t

# Parquet
if parquet_path.exists():
    try:
        t, _ = time_read_readable("Parquet", lambda: pd.read_parquet(parquet_path))
        read_times["parquet_read_s"] = t
    except Exception as e:
        read_times["parquet_read_s"] = None
        print("Parquet read failed:", e)
else:
    read_times["parquet_read_s"] = None

# Feather
if feather_path.exists():
    try:
        t, _ = time_read_readable("Feather", lambda: pd.read_feather(feather_path))
        read_times["feather_read_s"] = t
    except Exception as e:
        read_times["feather_read_s"] = None
        print("Feather read failed:", e)
else:
    read_times["feather_read_s"] = None

# HDF5
if hdf_path.exists():
    try:
        t, _ = time_read_readable("HDF5", lambda: pd.read_hdf(hdf_path, key="all"))
        read_times["hdf5_read_s"] = t
    except Exception as e:
        read_times["hdf5_read_s"] = None
        print("HDF5 read failed:", e)
else:
    read_times["hdf5_read_s"] = None

print("\nSummary write times (s):", write_times)
print("Summary read times (s):", read_times)


# 2) Creare subset filtrati e salvarli in tutti e quattro i formati.
#    Misurare la velocità di lettura e calcolare il totale vendite (revenue) del subset.

print("\n--- Creazione subset filtrati ---")
subset1 = df[(df["prezzo"] > 100) | (df["regione"] == "Nord")].copy()  # condizione richiesta
subset2 = df[df["revenue"] > 800].copy()  # esempio vendite elevate

print("subset1 rows:", len(subset1), "subset2 rows:", len(subset2))

# Percorsi subset
s1_csv = OUT_DIR / "subset1.csv"
s1_parquet = OUT_DIR / "subset1.parquet"
s1_feather = OUT_DIR / "subset1.feather"
s1_hdf = OUT_DIR / "subset1.h5"

s2_csv = OUT_DIR / "subset2.csv"
s2_parquet = OUT_DIR / "subset2.parquet"
s2_feather = OUT_DIR / "subset2.feather"
s2_hdf = OUT_DIR / "subset2.h5"

# Salvataggio subset1
subset1.to_csv(s1_csv, index=False)
try: subset1.to_parquet(s1_parquet, index=False)
except Exception as e: print("s1 parquet write failed:", e)
try: subset1.to_feather(s1_feather)
except Exception as e: print("s1 feather write failed:", e)
try: subset1.to_hdf(s1_hdf, key="s1", mode="w", format="table")
except Exception as e: print("s1 hdf write failed:", e)

# Salvataggio subset2
subset2.to_csv(s2_csv, index=False)
try: subset2.to_parquet(s2_parquet, index=False)
except Exception as e: print("s2 parquet write failed:", e)
try: subset2.to_feather(s2_feather)
except Exception as e: print("s2 feather write failed:", e)
try: subset2.to_hdf(s2_hdf, key="s2", mode="w", format="table")
except Exception as e: print("s2 hdf write failed:", e)

# Misura lettura subset1 e totale revenue
print("\n--- Misurazione lettura subset1 e somma revenue ---")
subset1_read_stats = {}
for label, path in [("csv", s1_csv), ("parquet", s1_parquet), ("feather", s1_feather), ("hdf", s1_hdf)]:
    if path.exists():
        try:
            t0 = time.perf_counter()
            if label == "csv":
                s = pd.read_csv(path)
            elif label == "parquet":
                s = pd.read_parquet(path)
            elif label == "feather":
                s = pd.read_feather(path)
            else:
                s = pd.read_hdf(path, key="s1")
            t = time.perf_counter() - t0
            total_revenue = s["revenue"].sum() if "revenue" in s.columns else None
            subset1_read_stats[label] = {"read_s": t, "rows": len(s), "total_revenue": total_revenue}
            print(f"subset1 {label}: read {t:.3f}s rows={len(s)} total_revenue={total_revenue}")
        except Exception as e:
            subset1_read_stats[label] = {"read_s": None, "rows": None, "total_revenue": None, "error": str(e)}
            print(f"Error reading subset1 {label}:", e)
    else:
        subset1_read_stats[label] = None
        print(f"subset1 {label} not found.")

# 3) Salvare due o più subset nello stesso file HDF5 usando chiavi diverse.
#    Leggere solo un subset e calcolare la media del prezzo,
#    poi leggere solo le prime 50 righe dello stesso subset usando slicing diretto.

multi_hdf = OUT_DIR / "multi_subsets.h5"
print("\n--- Salvando subset multipli nello stesso HDF5 ---")
try:
    subset1.to_hdf(multi_hdf, key="subset1", mode="w", format="table")
    subset2.to_hdf(multi_hdf, key="subset2", mode="a", format="table")
    print(f"Saved subset1 and subset2 into {multi_hdf}")
except Exception as e:
    print("Failed to save multi-subsets HDF5:", e)

# leggere solo subset2 e calcolare media prezzo
mean_price_subset2 = None
first50 = None
try:
    s2 = pd.read_hdf(multi_hdf, key="subset2")
    mean_price_subset2 = s2["prezzo"].mean() if "prezzo" in s2.columns else None
    # leggere prime 50 righe con start/stop
    first50 = pd.read_hdf(multi_hdf, key="subset2", start=0, stop=50)
    print(f"Mean price subset2 = {mean_price_subset2}, first50 rows read = {len(first50)}")
except Exception as e:
    print("Error reading subset2 from multi HDF5:", e)

# 4) Creare subset vendite elevate, salvarlo in Feather.
#    Leggerlo più volte in loop e misurare il tempo totale.

high_sales = df[df["revenue"] > 1000].copy()
high_feather = OUT_DIR / "high_sales.feather"
if len(high_sales) > 0:
    try:
        high_sales.to_feather(high_feather)
        print(f"Saved high_sales ({len(high_sales)} rows) to {high_feather}")
    except Exception as e:
        print("Saving high_sales to feather failed:", e)

# leggere in loop
n_loops = 20
loop_time = None
if high_feather.exists():
    t0 = time.perf_counter()
    for i in range(n_loops):
        try:
            _tmp = pd.read_feather(high_feather)
        except Exception as e:
            print("Read loop failed at iteration", i, ":", e)
            break
    loop_time = time.perf_counter() - t0
    print(f"Read high_sales.feather {n_loops} times in {loop_time:.3f}s")
else:
    print("high_sales feather not present, skipping loop read test.")

# Summary: stampa dei risultati e salvataggio sintetico dei tempi

summary = {
    "write_times": write_times,
    "read_times": read_times,
    "subset1_read_stats": subset1_read_stats,
    "mean_price_subset2": mean_price_subset2,
    "first50_rows_subset2": None if first50 is None else len(first50),
    "high_sales_loop_time_s": loop_time
}

print("\n--- SUMMARY ---")
for k, v in summary.items():
    print(f"{k}: {v}")

# Salvo summary su file CSV/JSON per consultazione (non obbligatorio)
import json
with open(OUT_DIR / "io_benchmark_summary.json", "w") as f:
    json.dump(summary, f, default=str, indent=2)

print("\nTutti i file (output) sono nella cartella:", OUT_DIR)
print("Esempio file creati (primi 30):")
for i, p in enumerate(sorted(OUT_DIR.glob("*"))):
    if i >= 30:
        break
    print(" -", p.name)