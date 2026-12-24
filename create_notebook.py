import nbformat as nbf

nb = nbf.v4.new_notebook()

cells = []

cells.append(nbf.v4.new_markdown_cell("""
# Exploratory Data Analysis – Roller Coaster Dataset

## Project Overview
This notebook performs Exploratory Data Analysis (EDA) using Python.

### Objectives
- Understand the dataset.
- Identify missing values and duplicates.
- Perform data cleaning.
- Generate statistical summaries.
- Visualize patterns and relationships.
"""))

cells.append(nbf.v4.new_code_cell("""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")
df = pd.read_csv("../dataset/raw_data.csv")

print("Dataset Shape:", df.shape)
df.head()
"""))

cells.append(nbf.v4.new_markdown_cell("## 1. Dataset Information"))

cells.append(nbf.v4.new_code_cell("""
df.info()
"""))

cells.append(nbf.v4.new_markdown_cell("## 2. Statistical Summary"))

cells.append(nbf.v4.new_code_cell("""
df.describe(include="all").T
"""))

cells.append(nbf.v4.new_markdown_cell("## 3. Missing Values Analysis"))

cells.append(nbf.v4.new_code_cell("""
missing = df.isnull().sum().sort_values(ascending=False)
print(missing[missing > 0])

plt.figure(figsize=(12, 6))
missing[missing > 0].head(15).plot(kind="bar")
plt.title("Missing Values Analysis")
plt.tight_layout()
plt.show()
"""))

cells.append(nbf.v4.new_markdown_cell("## 4. Duplicate Records"))

cells.append(nbf.v4.new_code_cell("""
print("Duplicate Records:", df.duplicated().sum())
"""))

cells.append(nbf.v4.new_markdown_cell("## 5. Cleaned Dataset"))

cells.append(nbf.v4.new_code_cell("""
cleaned = pd.read_csv("../dataset/cleaned_data.csv")
print("Cleaned Shape:", cleaned.shape)
print("Missing Values:", cleaned.isnull().sum().sum())
print("Duplicate Records:", cleaned.duplicated().sum())
cleaned.head()
"""))

cells.append(nbf.v4.new_markdown_cell("## 6. Speed Distribution"))

cells.append(nbf.v4.new_code_cell("""
sns.histplot(cleaned["speed_mph"].dropna(), bins=30, kde=True)
plt.title("Roller Coaster Speed Distribution")
plt.xlabel("Speed (mph)")
plt.show()
"""))

cells.append(nbf.v4.new_markdown_cell("## 7. Height Distribution"))

cells.append(nbf.v4.new_code_cell("""
sns.histplot(cleaned["height_value"].dropna(), bins=30, kde=True)
plt.title("Roller Coaster Height Distribution")
plt.xlabel("Height")
plt.show()
"""))

cells.append(nbf.v4.new_markdown_cell("## 8. Introduction Year"))

cells.append(nbf.v4.new_code_cell("""
sns.histplot(cleaned["year_introduced"].dropna(), bins=30)
plt.title("Roller Coaster Introduction Year")
plt.xlabel("Year")
plt.show()
"""))

cells.append(nbf.v4.new_markdown_cell("## 9. Manufacturer Analysis"))

cells.append(nbf.v4.new_code_cell("""
cleaned["Manufacturer"].value_counts().head(10).plot(kind="bar")
plt.title("Top 10 Manufacturers")
plt.ylabel("Number of Coasters")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()
"""))

cells.append(nbf.v4.new_markdown_cell("## 10. Correlation Analysis"))

cells.append(nbf.v4.new_code_cell("""
numeric = cleaned.select_dtypes(include=np.number)

plt.figure(figsize=(12, 8))
sns.heatmap(numeric.corr(), cmap="coolwarm", center=0)
plt.title("Correlation Heatmap")
plt.show()
"""))

cells.append(nbf.v4.new_markdown_cell("""
## Conclusion

The exploratory analysis examined roller coaster characteristics,
missing values, distributions, manufacturers and numerical relationships.

Python libraries including Pandas, NumPy, Matplotlib and Seaborn
were used to analyse and visualize the dataset.
"""))

nb["cells"] = cells
nb["metadata"] = {
    "kernelspec": {
        "display_name": "Python 3",
        "language": "python",
        "name": "python3"
    }
}

nbf.write(nb, "notebooks/eda_analysis.ipynb")

print("Jupyter Notebook created successfully!")
