# Build Your First Dataset

import pandas as pd

# Creating dataset
data = {
    "Study Hours": [1,2,3,4,5,6,7,8,9,10],
    "Marks": [35,40,50,55,65,70,78,85,90,95]
}

# Creating DataFrame
dataset = pd.DataFrame(data)

# Display dataset
print("===== STUDY HOURS VS MARKS DATASET =====")
print(dataset)

# Identifying features and labels
features = dataset[["Study Hours"]]
labels = dataset["Marks"]

print("\n===== FEATURES =====")
print(features)

print("\n===== LABELS =====")
print(labels)

# Relationship prediction
print("\nAs study hours increase, marks also increase.")