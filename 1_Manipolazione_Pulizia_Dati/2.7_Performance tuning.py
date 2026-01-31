# Esempio 1 - Downcasting numerico

import pandas as pd
import numpy as np

df = pd.DataFrame({
    "id": np.arange(1,1000001),
    "prezzo": np.random.uniform(1,100,1000000)
})

# calcolo di quanto consuma in MB
print ("Consumo iniziale di memoria (MB):")
print (df.memory_usage(deep=True).sum() / 1024**2)

# downcasting
# il downcast integrer rileva quanto può diminuire quel tipo
df["id"] = pd.to_numeric(df["id"], downcast="integer")
df["prezzo"] = pd.to_numeric(df["prezzo"], downcast="float")

# calcolo di quanto consuma in MB
print ("\nConsumo di memoria dopo il downcasting (MB):")
print (df.memory_usage(deep=True).sum() / 1024**2)

# Esempio 2 - Ottimizzazione memoria con tipi categorici

df =pd.DataFrame({
    "categoria": np.random.choice(["A", "B", "C", "D"], size = 1000000)
})

print ("Consumo iniziale di memoria (MB):")
print (df.memory_usage(deep=True).sum() / 1024**2)

# conversione category
df["categoria"] = df["categoria"].astype("category")

print ("\nConsumo di memoria dopo il downcasting (MB):")
print (df.memory_usage(deep=True).sum() / 1024**2)

# Esempio 3 - dataframe più colonne con conversioni automatiche

df = pd.DataFrame({
    "user_id": np.random.randint(1, 200001, 10000000),
    "product_category": np.random.choice(
        ["elettronica", "abbigliamento", "giocattoli", "libri"],
        size = 10000000
    ),
    "purchase_amount": np.random.uniform(5, 500, 10000000),
    "purchase_date": pd.date_range("2020-01-01", periods=10000000, freq="min").astype(str)
})


print ("Consumo iniziale di memoria (MB):")
print (df.memory_usage(deep=True).sum() / 1024**2)

#downcast su integer
df["user_id"] = pd.to_numeric(df["user_id"], downcast="integer")

# category
df["product_category"] = df["product_category"].astype("category")

#downcast su float
df["purchase_amount"] = pd.to_numeric(df["purchase_amount"], downcast="float")

#downcast su date
df["purchase_date"] = pd.to_datetime(df["purchase_date"])

print ("\nConsumo di memoria dopo il downcasting (MB):")
print (df.memory_usage(deep=True).sum() / 1024**2)