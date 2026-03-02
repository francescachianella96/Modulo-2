import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# esempio 1 - istogramma con KDE

np.random.seed(0)
data= np.random.normal(0, 1, 500)

fig, ax = plt.subplots(figsize=(7,5))
ax.hist(data, bins=25, color="skyblue", alpha=0.6, edgecolor="k")
sns.kdeplot(data, ax=ax, color="red", fill=True, alpha=0.3)

ax.set_title("Overlay Istogramma + KDE")
plt.show()

# esempio 2 - violinplot + swarmplot

df = pd.DataFrame({
    "gruppo": np.repeat(["A", "B", "C"], 20),
    "valore": np.random.randn(60) + np.repeat([0, 1, 2], 20)
})

fig, ax = plt.subplots(figsize=(7,5))
sns.violinplot(data=df, x="gruppo", y="valore", ax=ax, inner=None, color="lightgreen")
sns.swarmplot(data=df, x="gruppo", y="valore", ax=ax, color="darkgreen", size=5)
ax.set_title("Violinplot + Swarmplot")
plt.show()

# esempio 3 - heatmap + countour

data = np.random.rand(10, 10)
fig, ax = plt.subplots(figsize=(6,5))
sns.heatmap(data, ax=ax, cmap="YlGnBu", cbar=True)
contour = ax.contour(data, color="red", linewidths=1, alpha=0.7)
ax.set_title("Heatmap con contour overlay")
plt.show()

# esempio 4 - jointgrid ibrido

g = sns.JointGrid(data=df, x = "gruppo", y= "valore", height=5)
g.plot_joint(sns.scatterplot, color="blue", alpha=0.7)
g.plot_marginals(sns.histplot, kde=True, color="lightblue")

plt.suptitle("JointGrid ibrido")
plt.show()