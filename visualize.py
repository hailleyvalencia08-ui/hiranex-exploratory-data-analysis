import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

df = pd.read_csv("dataset/cleaned_data.csv")

os.makedirs("visualizations", exist_ok=True)

sns.set_theme(style="whitegrid")

# 1. Missing Values
plt.figure(figsize=(12, 6))
missing = pd.read_csv("dataset/raw_data.csv").isnull().sum()
missing = missing[missing > 0].sort_values(ascending=False).head(15)
missing.plot(kind="bar")
plt.title("Top 15 Columns with Missing Values")
plt.ylabel("Missing Count")
plt.tight_layout()
plt.savefig("visualizations/missing_values.png")
plt.close()

# 2. Coaster Speed
if "Speed" in df.columns:
    plt.figure(figsize=(10, 6))
    sns.histplot(df["Speed"], bins=30, kde=True)
    plt.title("Roller Coaster Speed Distribution")
    plt.tight_layout()
    plt.savefig("visualizations/coaster_speed.png")
    plt.close()

# 3. Coaster Height
height_col = "height_value" if "height_value" in df.columns else None
if height_col:
    plt.figure(figsize=(10, 6))
    sns.histplot(df[height_col], bins=30, kde=True)
    plt.title("Roller Coaster Height Distribution")
    plt.tight_layout()
    plt.savefig("visualizations/coaster_height.png")
    plt.close()

# 4. Year Distribution
year_col = "Year_Introduced" if "Year_Introduced" in df.columns else None
if year_col:
    plt.figure(figsize=(10, 6))
    sns.histplot(df[year_col], bins=30)
    plt.title("Roller Coaster Introduction Year")
    plt.tight_layout()
    plt.savefig("visualizations/year_distribution.png")
    plt.close()

# 5. Manufacturer Analysis
manufacturer_col = "Manufacturer" if "Manufacturer" in df.columns else None
if manufacturer_col:
    plt.figure(figsize=(12, 6))
    df[manufacturer_col].value_counts().head(10).plot(kind="bar")
    plt.title("Top 10 Roller Coaster Manufacturers")
    plt.ylabel("Number of Coasters")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig("visualizations/manufacturer_analysis.png")
    plt.close()

# 6. Correlation Heatmap
numeric_df = df.select_dtypes(include="number")
if len(numeric_df.columns) > 1:
    plt.figure(figsize=(12, 8))
    sns.heatmap(numeric_df.corr(), cmap="coolwarm", center=0)
    plt.title("Roller Coaster Correlation Heatmap")
    plt.tight_layout()
    plt.savefig("visualizations/correlation_heatmap.png")
    plt.close()

print("ALL VISUALIZATIONS GENERATED SUCCESSFULLY!")

for file in os.listdir("visualizations"):
    print(file)
