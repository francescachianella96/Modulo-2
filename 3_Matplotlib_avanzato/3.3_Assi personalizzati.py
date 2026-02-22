#Esempio 1
import numpy as np
import matplotlib.pyplot as plt

# generazione funzione esponenziale
x = np.arange(1, 31)
y = np.exp(0.2 * x)

fig, ax = plt.subplots()
ax.plot(x, y, marker='o')
#mettere la scala logaritmica
ax.set_yscale('log')
ax.set_xlabel('Giorno')
ax.set_ylabel('Casi (log)')
# con both andiamo a visualizzare le griglie per entrambe le scale
ax.grid(True, which='both', linestyle='--')
plt.show()

#Esempio 2
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker

fig, ax = plt.subplots()
values = [1200, 15000, 2300000, 50000000]
labels = ['A','B','C','D']
ax.bar(labels, values)

def thousands(x, pos):
    if x >= 1e9: return f'{x/1e9:.1f}B'
    if x >= 1e6: return f'{x/1e6:.1f}M'
    if x >= 1e3: return f'{x/1e3:.1f}K'
    return f'{int(x)}'

ax.yaxis.set_major_formatter(ticker.FuncFormatter(thousands))
ax.set_ylabel('Ricavi')
ax.set_title('Vendite (ticks abbreviati)')
plt.show()