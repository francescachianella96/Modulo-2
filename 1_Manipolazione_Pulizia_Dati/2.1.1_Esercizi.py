import pandas as pd
import numpy as np

# Esercizio 1
# Crea un dataframe con una colonna di temperature in celsius e aggiungi 
# una nuova colonna con la conversione in Fahrenheit

gradi = {"Celsius":(10,0,20,25,30,35,40,15,5,45)}
df = pd.DataFrame(gradi)
df["Fahrenheit"] = (df["Celsius"] * 9/5) + 32

# Esercizio 2
# Hai una colonna con punteggi numeri. Crea una nuova colonna che indichi
# "Promosso" se il punteggio e maggiore o uguale a 18 e bocciato altrimenti
# usando np.where()

voti = {"Voti":(18,30,25,22,6,10,5,27)}
df = pd.DataFrame(voti)
df["Esito"] = np.where(df["Voti"]>=18, "Promosso", "Bocciato")



# Esercizio 3
# Hai due colonne: "ore_lavorate e "paga_oraria", crea una nuova colonna che 
# calcoli il salario settimanale, applicando un bonus del 10% se le ore sono 
# superiori a 40

data = {"Ore_lavorate": (10,20,30,40,50,60), "Paga_oraria": (20,20,30,30,40,40)}
df = pd.DataFrame(data)

# formattazione più chiara come da soluzioni

df["Salario_settimanale"] = np.where(
    df["Ore_lavorate"]>40, 
    (df["Paga_oraria"]*df["Ore_lavorate"])*1.1, 
    (df["Paga_oraria"]*df["Ore_lavorate"])
    )

print (df)

