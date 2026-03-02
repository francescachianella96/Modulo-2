# #Esempio 1
# import matplotlib.pyplot as plt
# import mplcursors
# import numpy as np

# x = np.random.rand(50)
# y = np.random.rand(50)

# fig, ax = plt.subplots()
# scatter = ax.scatter(x, y)
# ax.set_title("Scatterplot interattivo con cursore")

# # Aggiungiamo cursore interattivo
# mplcursors.cursor(scatter, hover=True)
# plt.show()

# #Esempio 2
# import matplotlib.pyplot as plt
# from matplotlib.widgets import Slider
# import seaborn as sns
# import numpy as np

# # Dati simulati
# data = np.random.rand(10,10)
# fig, ax = plt.subplots()
# sns.heatmap(data, ax=ax, cmap="viridis")
# plt.subplots_adjust(bottom=0.25)

# # Slider per modificare un parametro (es. intensità)
# ax_slider = plt.axes([0.25, 0.1, 0.50, 0.03])
# slider = Slider(ax_slider, 'Intensità', 0.1, 2.0, valinit=1)

# def update(val):
#     scale = slider.val
#     ax.clear()
#     sns.heatmap(data*scale, ax=ax, cmap="viridis")
#     fig.canvas.draw_idle()

# slider.on_changed(update)
# plt.show()

# #Esempio 3
# import seaborn as sns
# import matplotlib.pyplot as plt
# import pandas as pd
# import numpy as np

# # Dataset simulato
# df = pd.DataFrame({
#     "X": np.random.rand(100),
#     "Y": np.random.rand(100),
#     "Gruppo": np.random.choice(["A", "B"], 100),
#     "Categoria": np.random.choice(["C1", "C2"], 100)
# })

# # FacetGrid
# g = sns.FacetGrid(df, col="Gruppo", row="Categoria", height=4)
# g.map_dataframe(sns.scatterplot, x="X", y="Y", hue="Categoria")
# g.add_legend()
# plt.show()