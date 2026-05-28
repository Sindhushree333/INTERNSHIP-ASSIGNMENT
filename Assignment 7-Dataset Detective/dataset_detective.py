# Dataset Detective

import pandas as pd

# Load dataset
# Replace 'data.csv' with your dataset file name
dataset = pd.read_csv("data.csv")

# Display top 5 rows
print("===== TOP 5 ROWS OF DATASET =====")
print(dataset.head())

# Find highest value column (numeric columns)
print("\n===== HIGHEST VALUE IN EACH NUMERIC COLUMN =====")

numeric_columns = dataset.select_dtypes(include=['int64', 'float64'])

for column in numeric_columns.columns:
    print(f"{column} : {dataset[column].max()}")

# Count missing values
print("\n===== MISSING VALUES COUNT =====")
print(dataset.isnull().sum())

# Basic dataset information
print("\n===== DATASET INFORMATION =====")
print(dataset.info())

# 5 Insights
print("\n===== 5 INSIGHTS FROM DATASET =====")

print("1. The dataset contains both numeric and non-numeric data.")
print("2. Some columns may contain missing values.")
print("3. Numeric columns have different maximum values.")
print("4. The top rows help understand dataset structure and patterns.")
print("5. Data cleaning may be required before analysis or machine learning.")