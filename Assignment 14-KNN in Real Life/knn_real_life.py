# Simple KNN Similarity Example

from sklearn.neighbors import NearestNeighbors
import numpy as np

# User movie ratings dataset
data = np.array([
    [5, 2, 1],  # Rahul
    [5, 3, 1],  # Sneha
    [1, 5, 4]   # Amit
])

users = ["Rahul", "Sneha", "Amit"]

# KNN model
model = NearestNeighbors(n_neighbors=2, metric='euclidean')
model.fit(data)

# Find nearest neighbors for Rahul
distances, indices = model.kneighbors([data[0]])

print("Nearest neighbors for Rahul:")

for i in indices[0]:
    print(users[i])