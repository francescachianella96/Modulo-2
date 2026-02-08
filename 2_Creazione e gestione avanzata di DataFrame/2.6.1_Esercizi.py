# Esercizio 1
# Creare un df con prodotti di un negozio, selezionare quelli con prezzo > 50 usando boolean indexing e creare copia indipendente
# Aggiungere colonna "Costoso", con true se prezzo > 100
# Ordinare inplace per prezzo decrescente

import pandas as pd

# Creazione DataFrame iniziale
prodotti = pd.DataFrame({
    "Prodotto": ["Scarpe", "Maglietta", "Orologio", "Borsa", "Cintura", "Cappotto"],
    "Prezzo": [80, 30, 150, 90, 45, 200],
    "Categoria": ["Abbigliamento", "Abbigliamento", "Accessori", "Accessori", "Accessori", "Abbigliamento"]
})

print("DataFrame originale:\n", prodotti, "\n")

# Selezione prodotti con prezzo > 50
filtro = prodotti["Prezzo"] > 50
prodotti_filtrati = prodotti.loc[filtro].copy()  # copia indipendente

# Aggiunta colonna "Costoso"
prodotti_filtrati["Costoso"] = prodotti_filtrati["Prezzo"] > 100

# Ordinamento in-place per prezzo decrescente
prodotti_filtrati.sort_values(by="Prezzo", ascending=False, inplace=True)

print("Prodotti filtrati, con colonna 'Costoso' e ordinati per prezzo:\n", prodotti_filtrati)

# Esercizio 2
# Creare un df con libri (titolo, autore, pagine, prezzo)
# Selezionare libri con più di 300 pagine e creare una copia indipendente
# Aggiungere colonna "Lungo" se ha più di 400 pagine
# Ordinare per prezzo crescente in-place

libri = pd.DataFrame({
    "Titolo": ["Il Signore degli Anelli", "1984", "Il Nome della Rosa", "La Divina Commedia", "Harry Potter", "Il Piccolo Principe"],
    "Autore": ["Tolkien", "Orwell", "Eco", "Dante", "Rowling", "Saint-Exupéry"],
    "Pagine": [1200, 328, 512, 700, 450, 120],
    "Prezzo": [35, 15, 22, 30, 25, 10]
})

print("DataFrame originale:\n", libri, "\n")

# Selezione libri con più di 300 pagine
filtro = libri["Pagine"] > 300
libri_filtrati = libri.loc[filtro].copy()  # copia indipendente

# Aggiunta colonna "Lungo"
libri_filtrati["Lungo"] = libri_filtrati["Pagine"] > 400

# Ordinamento in-place per prezzo crescente
libri_filtrati.sort_values(by="Prezzo", ascending=True, inplace=True)

print("Libri filtrati, con colonna 'Lungo' e ordinati per prezzo crescente:\n", libri_filtrati)


# Esercizio 3
# Creare un df con clienti (nome, città, spesa_totale)
# Selezionare clienti con spesa > 100, creare copia indipendente e aggiungere
# colonna "VIP" che sarà true se spesa > 1500, ordinare spesa decrescente e resettare l'indice

clienti = pd.DataFrame({
    "Nome": ["Luca", "Sara", "Marco", "Giulia", "Anna", "Paolo"],
    "Città": ["Roma", "Milano", "Napoli", "Torino", "Firenze", "Roma"],
    "SpesaTotale": [800, 1200, 2000, 950, 1700, 1100]
})

print("DataFrame originale:\n", clienti, "\n")

# Selezione clienti con spesa > 1000
filtro = clienti["SpesaTotale"] > 1000
clienti_filtrati = clienti.loc[filtro].copy()  # copia indipendente

# Aggiunta colonna "VIP"
clienti_filtrati["VIP"] = clienti_filtrati["SpesaTotale"] > 1500

# Ordinamento per spesa decrescente
clienti_filtrati.sort_values(by="SpesaTotale", ascending=False, inplace=True)

# Reset indice
clienti_filtrati.reset_index(drop=True, inplace=True)

print("Clienti filtrati, con colonna 'VIP', ordinati e con indice resettato:\n", clienti_filtrati)