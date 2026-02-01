import pandas as pd
import numpy as np

df = pd.DataFrame({
    "id": np.arange(1,100001, dtype=np.int64),
    "name": np.random.choice(["Alice", "Bob", "Carla", "David"], size=100000),
    "salary": np.random.uniform(1000, 5000, size=100000)
})

df.to_csv("data.csv", index=False)

# selezionare colonne da importare
df = pd.read_csv("data.csv", usecols=["id", "name", "salary"])

# pulizia db - eliminazione duplicati e valori nulli
df = df.drop_duplicates().dropna(subset=["salary"])

# ottimizzazione numerica

df["id"] = df["id"].astype(np.int32)
df["salary"] = df["salary"].astype(np.float32)

print (df.info(memory_usage="deep"))

#anonimizzazione dei dati

import hashlib

salt = "mysalt123"
df["name_hmac"] = df["name"].map(
    lambda x: hashlib.sha256((salt+x).encode()).hexdigest()
)

# map consente di applicare la formula a tutte le righe del db
# il metodo sha256 consente di aggiungere la codifica da noi decisa nella variabile salt + una x randomica
# dobbiamo usare encode e hexdigest perché sha lavora in esadecimale
# avremmo così colonne da 64 bit crittografate

# indicizzazione

df = df.set_index("id")

# raggruppamento per nome hasato

mean_salary = df.groupby("name_hmac")["salary"].mean()
print (mean_salary.head())