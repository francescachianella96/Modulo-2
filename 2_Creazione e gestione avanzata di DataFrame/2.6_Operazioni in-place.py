#Esempio 1
import pandas as pd

df = pd.DataFrame({
    "Studente": ["Anna", "Luca", "Marco", "Giulia", "Sara"],
    "Materia": ["Matematica", "Fisica", "Matematica", "Chimica", "Matematica"],
    "Voto": [27, 24, 30, 28, 26],
    "Classe": ["A", "B", "A", "C", "B"]
})

matematica = df[df["Materia"] == "Matematica"].copy()

matematica["Voto_arrotondato"] = matematica["Voto"].apply(lambda x: x + 1 if x < 28 else x)

print(matematica)
print(df)

#Esempio 2
prodotti = pd.DataFrame({
    "Prodotto": ["Laptop", "Mouse", "Tastiera", "Monitor"],
    "Categoria": ["Tecnologia", "Accessori", "Accessori", "Tecnologia"],
    "Prezzo": [1200, 25, 45, 300],
    "Quantità": [5, 50, 30, 10]
})

prodotti.drop(columns=["Categoria", "Quantità"], inplace=True)

prodotti.sort_values("Prezzo", ascending=False, inplace=True)

prodotti["Fatturato"] = prodotti["Prezzo"] * 2

print(prodotti)

#Esempio 3
dipendenti = pd.DataFrame({
    "Dipendente": ["Mario", "Laura", "Gianni", "Elena", "Paolo"],
    "Reparto": ["IT", "HR", "IT", "Marketing", "IT"],
    "Età": [40, 30, 28, 35, 50],
    "Stipendio": [2500, 2000, 1800, 2200, 3000]
})

top_dipendenti = dipendenti[dipendenti["Stipendio"] > 2000].copy()

top_dipendenti["Senior"] = top_dipendenti["Età"].apply(lambda x: True if x >= 35 else False)

top_dipendenti.sort_values("Stipendio", ascending=False, inplace=True)
top_dipendenti.reset_index(drop=True, inplace=True)

print(top_dipendenti)
print(dipendenti)

#Esempio 4
df_clienti = pd.DataFrame({
    "Cliente": ["Alice", "Bob", "Carla", "Daniele", "Elisa"],
    "Spesa": [1200, 800, 950, 1500, 2000],
    "Città": ["Roma", "Milano", "Roma", "Torino", "Milano"]
})

top_clienti = df_clienti[df_clienti["Spesa"] > 1000].copy()

top_clienti["VIP"] = top_clienti["Spesa"].apply(lambda x: True if x > 1500 else False)

top_clienti.sort_values("Spesa", ascending=False, inplace=True)
top_clienti.reset_index(drop=True, inplace=True)

print(top_clienti)
print(df_clienti)