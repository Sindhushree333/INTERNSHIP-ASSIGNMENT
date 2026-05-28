# Data Doctor

import pandas as pd

# Load dataset
# Replace 'data.csv' with your dataset file name
dataset = pd.read_csv("data.csv")

print("===== ORIGINAL DATASET =====")
print(dataset.head())

# Handling missing values
# Filling numeric missing values with column mean
numeric_columns = dataset.select_dtypes(include=['int64', 'float64']).columns

for column in numeric_columns:
    dataset[column].fillna(dataset[column].mean(), inplace=True)

# Filling text missing values with 'Unknown'
text_columns = dataset.select_dtypes(include=['object']).columns

for column in text_columns:
    dataset[column].fillna("Unknown", inplace=True)

# Removing duplicate rows
dataset.drop_duplicates(inplace=True)

# Standardizing text columns
for column in text_columns:
    dataset[column] = dataset[column].str.strip().str.lower()

print("\n===== CLEANED DATASET =====")
print(dataset.head())

# Display missing values after cleaning
print("\n===== MISSING VALUES AFTER CLEANING =====")
print(dataset.isnull().sum())

# Save cleaned dataset
dataset.to_csv("cleaned_data.csv", index=False)

print("\nCleaned dataset saved as 'cleaned_data.csv'")

# Why Data Cleaning Matters
print("\n===== WHY DATA CLEANING MATTERS =====")

print("1. Improves data accuracy and quality.")
print("2. Removes incorrect or duplicate information.")
print("3. Helps machine learning models perform better.")
print("4. Makes data analysis more reliable.")
print("5. Ensures consistent and standardized data.")