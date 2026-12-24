# Exploratory Data Analysis (EDA) – Roller Coaster Dataset

## Project Overview

This project performs Exploratory Data Analysis (EDA) on a roller coaster dataset using Python. The main objective is to understand the dataset, identify patterns and trends, handle missing values, analyse numerical relationships, and present meaningful insights through visualizations.

## Objectives

- Understand the structure and characteristics of the dataset.
- Identify and handle missing values.
- Detect and remove duplicate records.
- Perform statistical analysis on numerical columns.
- Explore relationships between different variables.
- Create visualizations to identify patterns and trends.
- Generate a cleaned dataset and an EDA report.

## Tools and Technologies

- Python
- Pandas – Data manipulation and analysis
- NumPy – Numerical operations
- Matplotlib – Data visualization
- Seaborn – Statistical visualization
- Jupyter Notebook – Interactive analysis
- Visual Studio Code – Development environment
- GitHub – Project version control and hosting

## Project Structure

```text
hiranex-exploratory-data-analysis/
│
├── dataset/
│   ├── raw_data.csv
│   └── cleaned_data.csv
│
├── notebooks/
│   ├── eda_analysis.ipynb
│   └── executed_eda_analysis.ipynb
│
├── visualizations/
│   ├── coaster_height.png
│   ├── coaster_speed.png
│   ├── correlation_heatmap.png
│   ├── manufacturer_analysis.png
│   ├── missing_values.png
│   └── year_distribution.png
│
├── report/
│   └── eda_report.txt
│
├── main.py
├── clean_data.py
├── visualize.py
├── year_graph.py
├── create_report.py
├── create_notebook.py
├── requirements.txt
└── README.md
```

## Dataset Description

The project uses a roller coaster dataset containing information about different roller coasters and their characteristics.

The dataset contains:

- **Rows:** 1,087
- **Columns:** 56

Some important attributes include:

- Name
- Manufacturer
- Year Introduced
- Speed
- Height
- Type
- Location

## Data Cleaning

The following preprocessing steps were performed:

1. Loaded the raw dataset using Pandas.
2. Checked for missing values.
3. Handled missing numerical values using median values.
4. Handled missing categorical values using the label `Unknown`.
5. Removed duplicate records.
6. Saved the cleaned dataset as `cleaned_data.csv`.

### Cleaning Results

| Description | Result |
|---|---:|
| Total
