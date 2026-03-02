#Esempio 1
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

np.random.seed(0)
df = pd.DataFrame(np.random.randn(100, 5), columns=list("ABCDE"))
corr = df.corr()

sns.heatmap(corr, annot=True, cmap="coolwarm", center=0)
plt.title("Matrice di correlazione")
plt.show()

#Esempio 2
sns.pairplot(df, hue=np.random.choice(["Gruppo 1", "Gruppo 2"], size=100),
             kind="scatter", diag_kind="kde", plot_kws={"alpha":0.7})
plt.suptitle("Scatterplot Matrix con hue", y=1.02)
plt.show()

# #Esempio 3
# import networkx as nx

# G = nx.Graph()
# threshold = 0.3
# for i, col1 in enumerate(df.columns):
#     for j, col2 in enumerate(df.columns):
#         if i < j and abs(corr.loc[col1, col2]) > threshold:
#             G.add_edge(col1, col2, weight=corr.loc[col1, col2])

# pos = nx.spring_layout(G)
# edges = G.edges()
# weights = [G[u][v]['weight']*5 for u,v in edges]
# nx.draw(G, pos, with_labels=True, width=weights, node_color="skyblue", node_size=800)
# plt.title("Network Graph delle correlazioni")
# plt.show()

#Esempio 4
from sklearn.decomposition import PCA

pca = PCA(n_components=2)
components = pca.fit_transform(df)
plt.figure(figsize=(6,5))
plt.scatter(components[:,0], components[:,1], alpha=0.7)
for i, col in enumerate(df.columns):
    plt.arrow(0,0, pca.components_[0,i]*3, pca.components_[1,i]*3,
              color='r', alpha=0.5)
    plt.text(pca.components_[0,i]*3.2, pca.components_[1,i]*3.2, col, color='r')
plt.xlabel("PC1")
plt.ylabel("PC2")
plt.title("Biplot PCA")
plt.show()