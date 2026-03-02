#Esempio 1
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

np.random.seed(0)
df = pd.DataFrame({
    "x": np.random.normal(0, 1, 200),
    "y": np.random.normal(0, 1, 200)
})

scaler = StandardScaler()
scaled = scaler.fit_transform(df)
kmeans = KMeans(n_clusters=3, random_state=0)
df["cluster"] = kmeans.fit_predict(scaled)

sns.scatterplot(data=df, x="x", y="y", hue="cluster", palette="Set2", s=70)
plt.title("Clustering K-Means con Seaborn")
plt.show()

#Esempio 2
df["z"] = np.random.normal(0, 1, 200)
sns.pairplot(df, hue="cluster", palette="husl", corner=True)
plt.suptitle("Pairplot con cluster", y=1.02)
plt.show()

#Esempio 3
centroids = pd.DataFrame(kmeans.cluster_centers_, columns=["x", "y"])
sns.heatmap(centroids, annot=True, cmap="coolwarm")
plt.title("Heatmap dei centroidi del clustering")
plt.show()