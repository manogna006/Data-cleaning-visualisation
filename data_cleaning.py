import pandas as pd
import matplotlib.pyplot as plt
import os

# Create folders if they don't exist
os.makedirs("dataset", exist_ok=True)
os.makedirs("visualizations", exist_ok=True)

# Load dataset
df = pd.read_csv("Dataset_titanic.csv")

print("First 5 Rows:")
print(df.head())

print("\nDataset Info:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

# Fill missing values
df["Age"] = df["Age"].fillna(df["Age"].median())
df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])

# Drop Cabin column
if "Cabin" in df.columns:
    df.drop(columns=["Cabin"], inplace=True)

# Remove duplicates
df.drop_duplicates(inplace=True)

# Remove Fare outliers using IQR
Q1 = df["Fare"].quantile(0.25)
Q3 = df["Fare"].quantile(0.75)
IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

df = df[(df["Fare"] >= lower) & (df["Fare"] <= upper)]

# Save cleaned dataset
df.to_csv("dataset/cleaned_titanic.csv", index=False)

# -------------------------
# Age Distribution Histogram
# -------------------------
plt.figure(figsize=(8,5))
plt.hist(df["Age"], bins=20)
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Count")
plt.savefig("visualizations/age_distribution.png")
plt.close()

# -------------------------
# Gender Distribution Bar Chart
# -------------------------
gender_counts = df["Sex"].value_counts()

plt.figure(figsize=(6,5))
plt.bar(gender_counts.index, gender_counts.values)
plt.title("Gender Distribution")
plt.xlabel("Gender")
plt.ylabel("Count")
plt.savefig("visualizations/gender_distribution.png")
plt.close()

# -------------------------
# Survival Count Bar Chart
# -------------------------
survival_counts = df["Survived"].value_counts()

plt.figure(figsize=(6,5))
plt.bar(["Not Survived", "Survived"], survival_counts.values)
plt.title("Survival Count")
plt.ylabel("Passengers")
plt.savefig("visualizations/survival_count.png")
plt.close()

# -------------------------
# Fare Boxplot
# -------------------------
plt.figure(figsize=(6,5))
plt.boxplot(df["Fare"])
plt.title("Fare Boxplot")
plt.ylabel("Fare")
plt.savefig("visualizations/fare_boxplot.png")
plt.close()

# -------------------------
# Correlation Heatmap (using Matplotlib)
# -------------------------
corr = df.corr(numeric_only=True)

plt.figure(figsize=(8,6))
plt.imshow(corr, cmap="coolwarm", interpolation="nearest")
plt.colorbar()
plt.xticks(range(len(corr.columns)), corr.columns, rotation=90)
plt.yticks(range(len(corr.columns)), corr.columns)
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig("visualizations/correlation_heatmap.png")
plt.close()

print("\nProject Completed Successfully!")
print("Cleaned dataset saved in dataset/cleaned_titanic.csv")
print("Graphs saved in visualizations/ folder")