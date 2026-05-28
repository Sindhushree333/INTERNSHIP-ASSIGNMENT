# Customer Segmentation using K-Means Clustering

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

# Sample Mall Dataset
data = {
    "Annual Income": [15, 16, 17, 18, 19, 60, 62, 64, 65, 67],
    "Spending Score": [39, 40, 42, 43, 45, 70, 72, 74, 76, 78]
}

# Creating DataFrame
dataset = pd.DataFrame(data)

print("===== MALL CUSTOMER DATASET =====")
print(dataset)

# Selecting features
X = dataset[["Annual Income", "Spending Score"]]

# Applying K-Means Clustering
kmeans = KMeans(n_clusters=2, random_state=42)

dataset["Cluster"] = kmeans.fit_predict(X)

# Display clustered dataset
print("\n===== CUSTOMER SEGMENTS =====")
print(dataset)

# Plotting clusters
plt.scatter(dataset["Annual Income"], dataset["Spending Score"], c=dataset["Cluster"])

plt.xlabel("Annual Income")
plt.ylabel("Spending Score")
plt.title("Customer Segmentation using K-Means")

plt.show()

# Description of customer groups
print("\n===== CUSTOMER GROUP DESCRIPTIONS =====")

print("Cluster 0: Customers with lower income and lower spending habits.")
print("Cluster 1: Customers with higher income and higher spending habits.")