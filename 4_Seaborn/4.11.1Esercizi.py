# Esercizio 1
# Provare tutti i temi predefiniti di Seaborn (darkgrid, whitegrid, dark, white, ticks) e confrontarne l’effetto su uno stesso grafico.

import seaborn as sns
import matplotlib.pyplot as plt

tips = sns.load_dataset("tips")
themes = ["darkgrid", "whitegrid", "dark", "white", "ticks"]

for theme in themes:
    sns.set_theme(style=theme)
    plt.figure(figsize=(6,4))
    sns.histplot(tips["total_bill"], bins=20, color="skyblue", edgecolor="black")
    plt.title(f"Grafico con tema: {theme}")
    plt.show()

# Esercizio 2
# Creare una palette personalizzata basata su tre colori aziendali e applicarla a un grafico a barre.

colors = ["#1f77b4", "#ff7f0e", "#2ca02c"]  # colori aziendali: blu, arancione, verde
palette = sns.color_palette(colors)

plt.figure(figsize=(8,5))
sns.barplot(x="day", y="total_bill", data=tips, palette=palette)
plt.title("Grafico a barre con palette aziendale")
plt.show()

# Esercizio 3
# Impostare un font personalizzato e modificare dimensioni e peso del testo per migliorare la leggibilità.

sns.set_theme(style="whitegrid")
plt.figure(figsize=(8,5))
sns.histplot(tips["tip"], bins=15, color="lightcoral", edgecolor="black")
plt.title("Distribuzione delle mance", fontsize=16, fontweight='bold', fontname='Arial')
plt.xlabel("Tip", fontsize=14, fontweight='bold', fontname='Arial')
plt.ylabel("Frequenza", fontsize=14, fontweight='bold', fontname='Arial')
plt.show()

# Esercizio 4
# Scrivere una funzione che imposti automaticamente stile, palette e font, creando un tema aziendale riutilizzabile.


def set_company_theme(palette_colors=["#1f77b4", "#ff7f0e", "#2ca02c"], font_name="Arial", font_size=12):
    sns.set_theme(style="whitegrid", palette=palette_colors)
    import matplotlib as mpl
    mpl.rcParams['font.family'] = font_name
    mpl.rcParams['font.size'] = font_size
    mpl.rcParams['axes.titlesize'] = font_size + 4
    mpl.rcParams['axes.labelsize'] = font_size + 2
    mpl.rcParams['axes.titleweight'] = 'bold'
    mpl.rcParams['axes.labelweight'] = 'bold'
    print(f"Tema aziendale applicato: palette={palette_colors}, font={font_name}")

# Test funzione
set_company_theme()

# Esercizio 5
# Applicare il tema aziendale a più grafici in un unico notebook, verificando la coerenza visiva.

set_company_theme()  # applica il tema a tutti i grafici successivi

plt.figure(figsize=(8,5))
sns.barplot(x="day", y="total_bill", data=tips)
plt.title("Grafico a barre - tema aziendale")
plt.show()

plt.figure(figsize=(8,5))
sns.boxplot(x="day", y="tip", data=tips)
plt.title("Boxplot - tema aziendale")
plt.show()

plt.figure(figsize=(8,5))
sns.violinplot(x="day", y="tip", data=tips)
plt.title("Violinplot - tema aziendale")
plt.show()