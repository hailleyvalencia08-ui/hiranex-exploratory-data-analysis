import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create output folders
os.makedirs("dataset", exist_ok=True)
os.makedirs("visualizations", exist_ok=True)
os.makedirs("report", exist_ok=True)

print("=" * 50)
print("EXPLORATORY DATA ANALYSIS")
print("ROLLER COASTER DATASET")
print("=" * 50)

# Load dataset
df = pd.read_csv("dataset/raw_data.csv")

# Dataset overview
print("\n1. DATASET OVERVIEW")
print("Shape:", df.shape)
print("\nFirst 5 rows:")
print(df.head())

print("\n2. DATASET INFORMATION")
df.info()

# Statistical summary
print("\n3. STATISTICAL SUMMARY")
print(df.describe(include="all").T)

# Missing values
print("\n4. MISSING VALUES")
missing = df.isnull().sum()
print(missing[missing > 0].sort_values(ascending=False))

print("\nTotal Missing Values:", df.isnull().sum().sum())

# Duplicate records
print("\n5. DUPLICATE RECORDS")
print("Duplicates:", df.duplicated().sum())

# Numerical columns
numeric_columns = df.select_dtypes(include=np.number).columns

print("\n6. NUMERICAL COLUMNS")
print(list(numeric_columns))

# Correlation
if len(numeric_columns) > 1:
    correlation = df[numeric_columns].corr()
    print("\n7. CORRELATION ANALYSIS")
    print(correlation)

print("\nEDA INITIAL ANALYSIS COMPLETED!")
