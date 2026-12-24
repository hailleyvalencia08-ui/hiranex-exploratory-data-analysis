import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("dataset/cleaned_data.csv")

df["year_introduced"] = pd.to_numeric(
    df["year_introduced"], errors="coerce"
)

plt.figure(figsize=(12, 6))

sns.histplot(
    df["year_introduced"].dropna(),
    bins=30,
    kde=True
)

plt.title("Roller Coaster Introduction Year Distribution")
plt.xlabel("Year Introduced")
plt.ylabel("Number of Roller Coasters")

plt.tight_layout()
plt.savefig("visualizations/year_distribution.png")
plt.close()

print("Year distribution graph generated successfully!")
