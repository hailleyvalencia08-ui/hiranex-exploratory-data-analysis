import pandas as pd
import os

raw = pd.read_csv("dataset/raw_data.csv")
df = pd.read_csv("dataset/cleaned_data.csv")

os.makedirs("report", exist_ok=True)

numeric = df.select_dtypes(include="number")

with open("report/eda_report.txt", "w") as f:

    f.write("EXPLORATORY DATA ANALYSIS REPORT\n")
    f.write("ROLLER COASTER DATASET\n")
    f.write("=" * 55 + "\n\n")

    f.write("1. INTRODUCTION\n")
    f.write("This project performs Exploratory Data Analysis on a ")
    f.write("roller coaster dataset using Python.\n")
    f.write("The objective is to understand patterns, distributions, ")
    f.write("and relationships in roller coaster characteristics.\n\n")

    f.write("2. DATASET OVERVIEW\n")
    f.write(f"Original dataset shape: {raw.shape}\n")
    f.write(f"Cleaned dataset shape: {df.shape}\n")
    f.write(f"Number of columns: {df.shape[1]}\n")
    f.write(f"Number of records: {df.shape[0]}\n\n")

    f.write("3. DATA CLEANING\n")
    f.write(f"Original missing values: {raw.isnull().sum().sum()}\n")
    f.write(f"Original duplicate rows: {raw.duplicated().sum()}\n")
    f.write(f"Missing values after cleaning: {df.isnull().sum().sum()}\n")
    f.write(f"Duplicate rows after cleaning: {df.duplicated().sum()}\n")
    f.write("Duplicate rows were removed. Missing numerical values ")
    f.write("were filled using column medians, and missing categorical ")
    f.write("values were labelled Unknown.\n\n")

    f.write("4. NUMERICAL SUMMARY\n")
    f.write(numeric.describe().to_string())
    f.write("\n\n")

    f.write("5. VISUALIZATION ANALYSIS\n")
    f.write("Six visualizations were generated:\n")
    f.write("- Missing Values Analysis\n")
    f.write("- Roller Coaster Speed Distribution\n")
    f.write("- Roller Coaster Height Distribution\n")
    f.write("- Introduction Year Distribution\n")
    f.write("- Top 10 Manufacturers\n")
    f.write("- Numerical Correlation Heatmap\n\n")

    f.write("6. KEY DATASET OBSERVATIONS\n")

    for col in ["speed_mph", "height_ft", "year_introduced"]:
        if col in df.columns:
            values = pd.to_numeric(df[col], errors="coerce").dropna()
            if not values.empty:
                f.write(
                    f"{col}: Minimum = {values.min():.2f}, "
                    f"Maximum = {values.max():.2f}, "
                    f"Average = {values.mean():.2f}\n"
                )

    if "Manufacturer" in df.columns:
        f.write("\nTop 5 manufacturers:\n")
        f.write(df["Manufacturer"].value_counts().head(5).to_string())
        f.write("\n")

    f.write("\n7. CONCLUSION\n")
    f.write("The analysis provides an overview of roller coaster ")
    f.write("characteristics, including speed, height, introduction ")
    f.write("year, manufacturers, and numerical relationships.\n")
    f.write("The visualizations help identify patterns and support ")
    f.write("further exploration of the dataset.\n\n")

    f.write("8. TOOLS AND TECHNOLOGIES\n")
    f.write("Python, Pandas, NumPy, Matplotlib and Seaborn.\n")

print("EDA REPORT GENERATED SUCCESSFULLY!")
print("Location: report/eda_report.txt")
