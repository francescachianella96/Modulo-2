# Esercizio 1
# Creare uno scatterplot interattivo con Matplotlib, aggiungendo tooltips per visualizzare valori delle coordinate al passaggio del mouse.

import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# Dataset sintetico
np.random.seed(42)
df = pd.DataFrame({
    'x': np.random.rand(50),
    'y': np.random.rand(50),
    'label': [f'P{i}' for i in range(50)]
})

fig, ax = plt.subplots(figsize=(8,6))
sc = ax.scatter(df['x'], df['y'], s=100, color='skyblue')
ax.set_title("Scatterplot interattivo con tooltip")
ax.set_xlabel("X")
ax.set_ylabel("Y")

# Funzione per tooltip
annot = ax.annotate("", xy=(0,0), xytext=(15,15), textcoords="offset points",
                    bbox=dict(boxstyle="round", fc="w"),
                    arrowprops=dict(arrowstyle="->"))
annot.set_visible(False)

def update_annot(ind):
    i = ind["ind"][0]
    pos = sc.get_offsets()[i]
    annot.xy = pos
    text = f"{df['label'][i]}: ({pos[0]:.2f}, {pos[1]:.2f})"
    annot.set_text(text)
    annot.get_bbox_patch().set_facecolor('lightyellow')
    annot.get_bbox_patch().set_alpha(0.9)

def hover(event):
    vis = annot.get_visible()
    if event.inaxes == ax:
        cont, ind = sc.contains(event)
        if cont:
            update_annot(ind)
            annot.set_visible(True)
            fig.canvas.draw_idle()
        else:
            if vis:
                annot.set_visible(False)
                fig.canvas.draw_idle()

fig.canvas.mpl_connect("motion_notify_event", hover)
plt.show()


# Esercizio 2
# Realizzare una heatmap interattiva con slider per modificare i valori dei dati o selezionare sottoinsiemi specifici.

# import seaborn as sns
# from ipywidgets import interact, IntSlider

# # Dataset sintetico
# data = np.random.rand(10,10)

# def plot_heatmap(threshold):
#     plt.figure(figsize=(6,5))
#     sns.heatmap(data, annot=True, fmt=".2f", cmap="coolwarm", mask=data<threshold)
#     plt.title(f"Heatmap con threshold >= {threshold}")
#     plt.show()

# interact(plot_heatmap, threshold=IntSlider(min=0, max=1, step=0.05, value=0))


# # Esercizio 3
# # Costruire un FacetGrid aggiornabile tramite un widget che permetta di filtrare categorie e gruppi, aggiornando i sottografici in tempo reale.

# # Dataset esempio: Tips
# tips = sns.load_dataset("tips")

# def plot_facet(day_filter):
#     g = sns.FacetGrid(tips[tips['day']==day_filter], col='sex', height=4, aspect=1)
#     g.map_dataframe(sns.scatterplot, x='total_bill', y='tip', hue='smoker')
#     g.add_legend()
#     g.fig.subplots_adjust(top=0.85)
#     g.fig.suptitle(f"FacetGrid per il giorno: {day_filter}")
#     plt.show()

# interact(plot_facet, day_filter=['Thur','Fri','Sat','Sun'])