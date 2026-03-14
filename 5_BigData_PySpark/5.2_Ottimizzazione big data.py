import pandas as pd
import numpy as np

# esempio 1 - verifica uso memoria

df = pd.DataFrame({
    "id": np.arange(3_000_000),
    "città": np.random.choice(["Roma", "Milano", "Napoli", "Torino", "Firenze"], 3_000_000),
    "vendite": np.random.uniform(10, 500, 3_000_000),
    "sconto": np.random.uniform(0, 0.3, 3_000_000)
})

print("Uso memoria iniziale (MB):", df.memory_usage(deep=True).sum() / 1e6)

df["città"] = df["città"].astype("category")
df["vendite"] = df["vendite"].astype("float32")
df["sconto"] = df["sconto"].astype("float32")

print("Uso memoria finale (MB):", df.memory_usage(deep=True).sum() / 1e6)

df.to_parquet("vendite_ottimizzato.parquet", compression="snappy")

print("Uso memoria iniziale (MB):", df.memory_usage(deep=True).sum() / 1e6)

# esempio 2 - ottimizzazione su colonne

import gc

df = pd.DataFrame({
    "cliente": np.random.randint(10000, 20000, 2_000_000),
    "spesa": np.random.uniform(5, 200, 2_000_000),
    "sconto": np.random.uniform(0, 0.3, 2_000_000)
})

print("Memoria iniziale (MB):", df.memory_usage(deep=True).sum() / 1e6)

df["spesa_netto"] = df["spesa"] *( 1 - df["sconto"])
df.drop(columns=["sconto"], inplace=True)

del gc.garbage[:]
gc.collect()

print("Memoria finale (MB):", df.memory_usage(deep=True).sum() / 1e6)