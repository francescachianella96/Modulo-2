# # Esercizio 1

# # Crea un grafico di una funzione sinusoidale con ampiezza e frequenza controllate da due slider. Aggiungi una checkbox per mostrare/nascondere una curva coseno.

# import numpy as np
# import matplotlib.pyplot as plt
# from matplotlib.widgets import Slider, CheckButtons

# # dati iniziali
# t = np.linspace(0, 2*np.pi, 1000)
# amp0 = 1.0
# freq0 = 1.0

# fig, ax = plt.subplots(figsize=(8,4))
# plt.subplots_adjust(left=0.1, bottom=0.25)

# # curve iniziali
# sin_line, = ax.plot(t, amp0 * np.sin(freq0 * t), label='sin(t)')
# cos_line, = ax.plot(t, amp0 * np.cos(freq0 * t), label='cos(t)', visible=False)

# ax.set_ylim(-2.5, 2.5)
# ax.set_xlabel('t')
# ax.set_title('Sinusoidale con ampiezza e frequenza variabili')

# # slider per ampiezza
# ax_amp = plt.axes([0.1, 0.12, 0.8, 0.03])
# s_amp = Slider(ax_amp, 'Ampiezza', 0.0, 2.0, valinit=amp0)

# # slider per frequenza
# ax_freq = plt.axes([0.1, 0.06, 0.8, 0.03])
# s_freq = Slider(ax_freq, 'Frequenza', 0.1, 5.0, valinit=freq0)

# # checkbox per mostrare/nascondere coseno
# rax = plt.axes([0.01, 0.4, 0.08, 0.12])
# check = CheckButtons(rax, ['coseno'], [False])

# def update(val):
#     A = s_amp.val
#     f = s_freq.val
#     sin_line.set_ydata(A * np.sin(f * t))
#     cos_line.set_ydata(A * np.cos(f * t))
#     fig.canvas.draw_idle()

# s_amp.on_changed(update)
# s_freq.on_changed(update)

# def toggle(label):
#     cos_line.set_visible(not cos_line.get_visible())
#     fig.canvas.draw_idle()

# check.on_clicked(toggle)

# ax.legend(loc='upper right')
# plt.show()

# # Esercizio 2

# # Aggiungi un pulsante per resettare il grafico e uno per salvare l’immagine in PNG.


# import numpy as np
# import matplotlib.pyplot as plt
# from matplotlib.widgets import Slider, Button

# t = np.linspace(0, 2*np.pi, 1000)
# amp0 = 1.0
# freq0 = 1.0

# fig, ax = plt.subplots(figsize=(8,4))
# plt.subplots_adjust(left=0.1, bottom=0.28)

# sin_line, = ax.plot(t, amp0 * np.sin(freq0 * t), label='sin(t)')
# ax.set_ylim(-2.5, 2.5)
# ax.set_xlabel('t')
# ax.set_title('Sinusoidale con Reset e Salva')

# # sliders
# ax_amp = plt.axes([0.1, 0.16, 0.8, 0.03])
# s_amp = Slider(ax_amp, 'Ampiezza', 0.0, 2.0, valinit=amp0)
# ax_freq = plt.axes([0.1, 0.12, 0.8, 0.03])
# s_freq = Slider(ax_freq, 'Frequenza', 0.1, 5.0, valinit=freq0)

# def update(val):
#     A = s_amp.val
#     f = s_freq.val
#     sin_line.set_ydata(A * np.sin(f * t))
#     fig.canvas.draw_idle()

# s_amp.on_changed(update)
# s_freq.on_changed(update)

# # pulsante reset
# ax_reset = plt.axes([0.1, 0.04, 0.15, 0.05])
# btn_reset = Button(ax_reset, 'Reset')

# def reset(event):
#     s_amp.reset()
#     s_freq.reset()
#     # slider.reset() fa già draw_idle ma assicuriamolo
#     update(None)

# btn_reset.on_clicked(reset)

# # pulsante salva
# ax_save = plt.axes([0.32, 0.04, 0.15, 0.05])
# btn_save = Button(ax_save, 'Salva PNG')

# def save_png(event):
#     filename = 'sinusoid_plot.png'
#     fig.savefig(filename, dpi=150, bbox_inches='tight')
#     print(f'Grafico salvato in: {filename}')

# btn_save.on_clicked(save_png)

# ax.legend()
# plt.show()

# # Esercizio 3

# # Usa ipywidgets per creare un piccolo dashboard con due slider (ampiezza e frequenza) e un dropdown per selezionare dataset diversi (simulati con NumPy). Il grafico deve aggiornarsi in tempo reale.

# import numpy as np
# import matplotlib.pyplot as plt
# import ipywidgets as widgets
# from IPython.display import display, clear_output

# # simulazione di dataset diversi
# t = np.linspace(0, 2*np.pi, 1000)
# def dataset_sin(amp, freq):
#     return amp * np.sin(freq * t)

# def dataset_cos(amp, freq):
#     return amp * np.cos(freq * t)

# def dataset_noise(amp, freq):
#     # freq poco usata qui ma la lasciamo per consistenza
#     rng = np.random.default_rng(seed=0)
#     return amp * (rng.normal(scale=0.5, size=t.shape) + 0.2*np.sin(freq*t))

# datasets = {
#     'Sinusoidale': dataset_sin,
#     'Coseno': dataset_cos,
#     'Rumore + sin': dataset_noise
# }

# # widget
# amp_slider = widgets.FloatSlider(value=1.0, min=0.0, max=2.0, step=0.01, description='Ampiezza')
# freq_slider = widgets.FloatSlider(value=1.0, min=0.1, max=5.0, step=0.01, description='Frequenza')
# dd = widgets.Dropdown(options=list(datasets.keys()), value='Sinusoidale', description='Dataset')

# out = widgets.Output()

# def update_plot(change=None):
#     with out:
#         clear_output(wait=True)
#         A = amp_slider.value
#         f = freq_slider.value
#         func = datasets[dd.value]
#         y = func(A, f)
#         fig, ax = plt.subplots(figsize=(8,3))
#         ax.plot(t, y, label=dd.value)
#         ax.set_ylim(-2.5, 2.5)
#         ax.set_xlabel('t')
#         ax.set_title(f'{dd.value} — Amp {A:.2f}, Freq {f:.2f}')
#         ax.legend()
#         plt.show()

# # collegamento
# amp_slider.observe(update_plot, names='value')
# freq_slider.observe(update_plot, names='value')
# dd.observe(update_plot, names='value')

# # layout e render iniziale
# widgets.VBox([widgets.HBox([amp_slider, freq_slider, dd]), out])
# update_plot()


# # Esercizio 4

# # Costruisci un’interfaccia con slider, checkbox e pulsanti, che permette di modificare e salvare grafici di dataset sintetici. Inserisci anche una legenda dinamica che si aggiorna in base alla selezione dei checkbox.

# import tkinter as tk
# from tkinter import ttk, filedialog, messagebox
# import numpy as np
# import matplotlib
# matplotlib.use('TkAgg')
# from matplotlib.figure import Figure
# from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# t = np.linspace(0, 2*np.pi, 1000)

# def make_sin(A, f): return A * np.sin(f * t)
# def make_cos(A, f): return A * np.cos(f * t)
# def make_noise(A, f):
#     rng = np.random.default_rng(123)
#     return A * (rng.normal(scale=0.5, size=t.shape) + 0.2*np.sin(f*t))

# class PlotApp:
#     def __init__(self, root):
#         self.root = root
#         root.title("Plotter Tkinter")
#         # frame controllo
#         ctrl = ttk.Frame(root)
#         ctrl.pack(side=tk.TOP, fill=tk.X, padx=5, pady=5)

#         ttk.Label(ctrl, text='Ampiezza').grid(row=0, column=0, sticky='w')
#         self.amp_var = tk.DoubleVar(value=1.0)
#         amp_scale = ttk.Scale(ctrl, from_=0.0, to=2.0, orient='horizontal', variable=self.amp_var, command=lambda _: self.update_plot())
#         amp_scale.grid(row=0, column=1, sticky='ew', padx=5)

#         ttk.Label(ctrl, text='Frequenza').grid(row=1, column=0, sticky='w')
#         self.freq_var = tk.DoubleVar(value=1.0)
#         freq_scale = ttk.Scale(ctrl, from_=0.1, to=5.0, orient='horizontal', variable=self.freq_var, command=lambda _: self.update_plot())
#         freq_scale.grid(row=1, column=1, sticky='ew', padx=5)

#         # checkbox per dataset
#         boxframe = ttk.Frame(ctrl)
#         boxframe.grid(row=0, column=2, rowspan=2, padx=10)
#         self.show_sin = tk.IntVar(value=1)
#         self.show_cos = tk.IntVar(value=0)
#         self.show_noise = tk.IntVar(value=0)
#         ttk.Checkbutton(boxframe, text='Sin', variable=self.show_sin, command=self.update_plot).pack(anchor='w')
#         ttk.Checkbutton(boxframe, text='Cos', variable=self.show_cos, command=self.update_plot).pack(anchor='w')
#         ttk.Checkbutton(boxframe, text='Noise', variable=self.show_noise, command=self.update_plot).pack(anchor='w')

#         # pulsanti
#         btnframe = ttk.Frame(ctrl)
#         btnframe.grid(row=0, column=3, rowspan=2, padx=5)
#         ttk.Button(btnframe, text='Reset', command=self.reset).pack(fill='x', pady=2)
#         ttk.Button(btnframe, text='Salva PNG', command=self.save_png).pack(fill='x', pady=2)
#         ttk.Button(btnframe, text='Esci', command=root.quit).pack(fill='x', pady=2)

#         # figura matplotlib
#         self.fig = Figure(figsize=(7,3))
#         self.ax = self.fig.add_subplot(111)
#         self.canvas = FigureCanvasTkAgg(self.fig, master=root)
#         self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=1)

#         self.lines = {}
#         self.update_plot()

#     def update_plot(self):
#         A = self.amp_var.get()
#         f = self.freq_var.get()
#         self.ax.clear()
#         legend_items = []
#         if self.show_sin.get():
#             y = make_sin(A, f)
#             l1, = self.ax.plot(t, y, label='sin')
#             self.lines['sin'] = l1
#             legend_items.append(l1)
#         if self.show_cos.get():
#             y = make_cos(A, f)
#             l2, = self.ax.plot(t, y, label='cos')
#             self.lines['cos'] = l2
#             legend_items.append(l2)
#         if self.show_noise.get():
#             y = make_noise(A, f)
#             l3, = self.ax.plot(t, y, label='noise')
#             self.lines['noise'] = l3
#             legend_items.append(l3)

#         if legend_items:
#             self.ax.legend()
#         self.ax.set_ylim(-2.5, 2.5)
#         self.ax.set_xlabel('t')
#         self.ax.set_title('Dataset sintetici — legenda dinamica')
#         self.canvas.draw_idle()

#     def reset(self):
#         self.amp_var.set(1.0)
#         self.freq_var.set(1.0)
#         self.show_sin.set(1)
#         self.show_cos.set(0)
#         self.show_noise.set(0)
#         self.update_plot()

#     def save_png(self):
#         fpath = filedialog.asksaveasfilename(defaultextension='.png', filetypes=[('PNG file','*.png')], title='Salva grafico come...')
#         if fpath:
#             self.fig.savefig(fpath, dpi=150, bbox_inches='tight')
#             messagebox.showinfo("Salvataggio", f"Grafico salvato in:\n{fpath}")

# if __name__ == '__main__':
#     root = tk.Tk()
#     app = PlotApp(root)
#     root.mainloop()