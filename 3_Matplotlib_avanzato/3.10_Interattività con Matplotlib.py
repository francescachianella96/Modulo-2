# #Esempio 1
# import numpy as np
# import matplotlib.pyplot as plt
# from matplotlib.widgets import Slider

# x = np.linspace(0, 10, 500)
# y = np.sin(x)

# fig, ax = plt.subplots()
# plt.subplots_adjust(bottom=0.25)
# line, = ax.plot(x, y)

# ax_amp = plt.axes([0.25, 0.1, 0.65, 0.03])
# slider_amp = Slider(ax_amp, 'Ampiezza', 0.1, 5.0, valinit=1)

# def update(val):
#     amp = slider_amp.val
#     line.set_ydata(amp * np.sin(x))
#     fig.canvas.draw_idle()

# slider_amp.on_changed(update)
# plt.show()

# #Esempio 2
# from matplotlib.widgets import Button

# def reset(event):
#     slider_amp.reset()

# ax_button = plt.axes([0.8, 0.025, 0.1, 0.04])
# button = Button(ax_button, 'Reset')
# button.on_clicked(reset)

# #Esempio 3
# from matplotlib.widgets import CheckButtons

# y2 = np.cos(x)
# lines = [line, ax.plot(x, y2, label="cos")[0]]

# ax_check = plt.axes([0.025, 0.5, 0.1, 0.15])
# check = CheckButtons(ax_check, ['sin', 'cos'], [True, True])

# def func(label):
#     index = 0 if label == 'sin' else 1
#     lines[index].set_visible(not lines[index].get_visible())
#     fig.canvas.draw_idle()

# check.on_clicked(func)

# #Esempio 4
# import ipywidgets as widgets
# from IPython.display import display

# amp_slider = widgets.FloatSlider(value=1, min=0.1, max=5.0, step=0.1, description='Ampiezza')
# display(amp_slider)

# def update_plot(change):
#     line.set_ydata(amp_slider.value * np.sin(x))
#     fig.canvas.draw_idle()

# amp_slider.observe(update_plot, names='value')

# #Esempio 5
# import tkinter as tk
# from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# root = tk.Tk()
# root.title("Grafico interattivo Tkinter")

# canvas = FigureCanvasTkAgg(fig, master=root)
# canvas.get_tk_widget().pack()
# canvas.draw()

# root.mainloop()