# Esercizio 1
# Crea un DataFrame con colonne: Studente, Materia, Voto, Classe, Età
# Seleziona tutti gli studenti con voto maggiore di 28 in matematica usando loc e boolean indexing
# Ordina i risultati per voto decrescente
# Aggiungi una colonna che indica "Ottimo" se voto > uguale 30, "Buono" se maggiore uguale a 28 e sufficiente altrimenti
# Calcola la media dei voti e crea una colonna booleana "Sopra_Media"

import pandas as pd

df_studenti = pd.DataFrame({
    "Studente": ["Anna", "Luca", "Marco", "Sara", "Giulia", "Paolo", "Elena", "Davide"],
    "Materia": ["Matematica", "Matematica", "Storia", "Matematica", "Matematica", "Storia", "Matematica", "Matematica"],
    "Voto": [30, 28, 25, 29, 27, 24, 30, 28],
    "Classe": ["5A", "5A", "5B", "5A", "5B", "5B", "5A", "5A"],
    "Età": [18, 19, 18, 18, 19, 18, 19, 18]
})

filtro_studenti = df_studenti.loc[(df_studenti["Materia"] =="Matematica") & (df_studenti["Voto"] > 28), ["Studente", "Classe", "Età", "Voto"]]

studenti_ordinato = filtro_studenti.sort_values(by="Età")

studenti_ordinato["Valutazione"] = ["Ottimo" if x >=30 else "Sufficiente" for x in studenti_ordinato["Voto"]]
print(studenti_ordinato)

# Esercizio 2
# Crea un dataframe con colonne: Prodotto, Categoria, Prezzo, Quantità e disponibilità.
# Usa Query per selezionare i prodotti dalla categoria "Tecnologia" e con prezzo tra 100 e 300
# Dal risultato usa iloc peer prendere le prime tre righe e solo le colonne prodotto e prezzo
# Aggiungi una colonna che calcola il fatturato Prezzo * Quantità
# Ordina il DataFrame per fatturato decrescente e calcola la media del fatturato per i prodotti selezionati

df_prodotti = pd.DataFrame({
    "Prodotto": [
        "Laptop", "Mouse", "Smartphone", "Monitor",
        "Tastiera", "Stampante", "Tablet", "Cuffie"
    ],
    "Categoria": [
        "Tecnologia", "Tecnologia", "Tecnologia", "Tecnologia",
        "Tecnologia", "Ufficio", "Tecnologia", "Tecnologia"
    ],
    "Prezzo": [900, 25, 650, 220, 45, 180, 300, 120],
    "Quantità": [5, 50, 10, 8, 30, 6, 12, 20],
    "Disponibilità": [True, True, False, True, True, True, False, True]
})

df_prodotti["Fatturato"] = df_prodotti["Prezzo"] * df_prodotti["Quantità"]

df_filtrato = df_prodotti.query('Categoria == "Tecnologia" and Prezzo >= 100 and Prezzo <= 300')

subset = df_filtrato.iloc[:3, [0, 2]]

df_ordinato = df_filtrato.sort_values(by="Fatturato", ascending=False)

media_fatturato = df_filtrato["Fatturato"].mean()

print(subset)
print(df_ordinato)
print(media_fatturato)


# Esercizio 3
# Crea un dataframe con colonne: Dipendente, Reparto, Età, Stipendio, AnniServizio
# Usa boolean indexing per selezionare i dipendenti con età maggiore 30 e stipendio sopra ai 200 oppure appartenenti al reparti IT
# Mostra solo Dipendente, Età, Stipendio
# Aggiungi una colonna che indica "Junior" se età minore di 35 e Senior altrimenti
# Raggruppa e calcola la media dello stipendio per reparto e categoria
# Ordina i risultati per stipendio medio decrescente

df_dipendenti = pd.DataFrame({
    "Dipendente": [
        "Mario", "Luisa", "Andrea", "Chiara",
        "Paolo", "Francesca", "Davide", "Elisa"
    ],
    "Reparto": [
        "IT", "HR", "IT", "Finance",
        "Marketing", "IT", "Finance", "HR"
    ],
    "Età": [28, 35, 42, 31, 29, 38, 45, 33],
    "Stipendio": [2200, 1900, 2800, 2400, 2100, 3000, 3200, 2000],
    "AnniServizio": [3, 10, 15, 6, 4, 12, 20, 8]
})



bool_ind = ((df_dipendenti["Età"] >= 30) & (df_dipendenti["Stipendio"] > 200)) | (df_dipendenti["Reparto"] == "IT")
risultato = df_dipendenti.loc[bool_ind, ["Dipendente", "Età", "Stipendio", "Reparto"]]

risultato["Età_gruppo"] = ["Junior" if x < 35 else "Senior" for x in risultato["Età"]]
media_categoria = risultato.groupby("Reparto")["Stipendio"].mean().reset_index()

media_ordinata = media_categoria.sort_values(by="Stipendio", ascending=False)
print (media_ordinata)
