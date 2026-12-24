import pandas as pd
import numpy as np

# Load original dataset
df = pd.read_csv("dataset/raw_data.csv")

print("Original Shape:", df.shape)

# Remove duplicate records
df = df.drop_duplicates()

# Clean column names
df.columns = df.columns.str.strip()

# Handle missing values
for col in df.columns:
    if df[col].isnull().sum() > 0:
        if pd.api.types.is_numeric_dtype(df[col]):
            df[col] = df[col].fillna(df[col].median())
        else:
            df[col] = df[col].fillna("Unknown")

# Save cleaned dataset
df.to_csv("dataset/cleaned_data.csv", index=False)

print("\nDATA CLEANING COMPLETED")
print("Cleaned Shape:", df.shape)
print("Remaining Missing Values:", df.isnull().sum().sum())
print("Remaining Duplicates:", df.duplicated().sum())
print("\nCleaned dataset saved successfully!")
