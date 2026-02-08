import pandas as pd

# Esesempio 1

df = pd.DataFrame({
    "Nome": ["Anna", "Luca", "Marco", "Giulia", "Sara", "Paolo", "Elena"],
    "Età": [23, 25, 31, 29, 22, 35, 28],
    "Città": ["Roma", "Milano", "Roma", "Torino", "Napoli", "Roma", "Milano"],
    "Spesa": [120, 80, 150, 90, 200, 130, 95]
})

# Creazione di un filtro per città roma ed età che poi ordina in base all'età 

roma = df.loc[(df["Città"] =="Roma") & (df["Spesa"] > 100), ["Nome", "Età", "Spesa"]]

roma_ordinato = roma.sort_values(by="Età")
print (roma_ordinato)

# aggiunta nuova colonna con condizione
roma_ordinato["Categoria"] = ["Alta" if x > 125 else "Media" for x in roma_ordinato["Spesa"]]
print(roma_ordinato)

# Esempio 2

subset = df.iloc[0:4, [1,3]]

media = subset.mean()
minimo = subset.min()
massimo = subset.max()

print("Subset selezionato:\n", subset)
print ("\n Statistiche descrittive:\n", "\n",media, "\n", minimo, "\n", massimo)

# Esempio 3 - boolean index

filtro = (df["Spesa"]> 100) | (df["Nome"].str.startswith("G"))
risultato = df.loc[filtro, ["Nome", "Età", "Città", "Spesa"]]

risultato = risultato.sort_values(by="Spesa", ascending=False)

risultato["Età_gruppo"] = ["Giovani" if x < 30 else "Adulti" for x in risultato["Età"]]

print (risultato)

# Esempio 4 - query

limite_spesa = 100
città_esclusa = "Milano"

risultato = df.query("Spesa> @limite_spesa and Città != @città_esclusa")[["Nome", "Città", "Spesa"]]

media_spesa = risultato["Spesa"].mean()

risultato["Sopra_media"] = risultato["Spesa"] > media_spesa

print (risultato)

# Esempio 5

filtro = (df["Spesa"] >90) & (df["Città"].isin(["Roma", "Napoli"]))
subset = df.loc[filtro, ["Nome", "Età", "Città", "Spesa"]]
subset = subset.sort_values(by=["Età", "Spesa"], ascending=[True, False])
subset["Categoria_spesa"] = ["Alta" if x > 150 else "Media" for x in subset["Spesa"]]
media_categoria = subset.groupby("Categoria_spesa")["Spesa"].mean().reset_index()

print (subset)
print ("\nMedia per categoria:\n", media_categoria)