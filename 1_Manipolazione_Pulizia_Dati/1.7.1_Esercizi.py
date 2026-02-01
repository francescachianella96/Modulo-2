# Esercizio 1
# Calcola la memoria occupata dal DataFrame con colonne int64 e float64
# Riduci i tipi numerici con il downcasting
# Confronta memoria prima e dopo, spiegando quali colonne hanno beneficiato di più


import pandas as pd
import numpy as np

df_num = pd.DataFrame({
    "interi": np.arange(1,1000000000),
    "float": np.random.uniform(1,100,1000000000)
})

print ("Consumo iniziale di memoria (MB):")
print (df_num.memory_usage(deep=True).sum() / 1024**2)

df_num["interi"] = pd.to_numeric(df_num["interi"], downcast="integer")
df_num["float"] = pd.to_numeric(df_num["float"], downcast="float")

print ("\nConsumo di memoria dopo il downcasting (MB):")
print (df_num.memory_usage(deep=True).sum() / 1024**2)

# Esercio 2
# Misura la memoria occupata da una colonna object con valori ripetuti
# Converti la colonna in category e calcola di nuovo la memoria
# Spiega perché la conversione porta vantaggi significativi in questo caso

df_str =pd.DataFrame({
    "stringa": np.random.choice(["A", "B", "C", "D"], size = 1000000)
})

print ("Consumo iniziale di memoria (MB):")
print (df_str.memory_usage(deep=True).sum() / 1024**2)

# conversione category
df_str["stringa"] = df_str["stringa"].astype("category")

print ("\nConsumo di memoria dopo il downcasting (MB):")
print (df_str["stringa"](deep=True).sum() / 1024**2)

# Esercizio 3
# Analizza la memoria inziale di un dataset con int64, float64, object e date in stringa
# Applica ottimizzazioni
# - downcast di interi e float
# - conversione colonne testuali in category
# - conversione date in datetime64
# Misura la memoria finale e discuti il trade-off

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