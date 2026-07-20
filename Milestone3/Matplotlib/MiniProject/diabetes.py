import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# Load Dataset
# -----------------------------
df = pd.read_csv("diabetes.csv")

print("First 5 Rows:")
print(df.head())

print("\nDataset Information:")
print(df.info())

# -----------------------------
# Pre-processing
# -----------------------------

# Remove duplicate rows
df = df.drop_duplicates()

# Handle missing values
# (Fill numerical columns with mean)
num_cols = df.select_dtypes(include=["int64", "float64"]).columns

for col in num_cols:
    df[col].fillna(df[col].mean(), inplace=True)

# -----------------------------
# Handle Categorical Data
# -----------------------------
# If any categorical columns exist, convert them
cat_cols = df.select_dtypes(include=["object"]).columns

if len(cat_cols) > 0:
    df = pd.get_dummies(df, drop_first=True)

print("\nProcessed Data:")
print(df.head())

# -----------------------------
# Univariate Analysis
# -----------------------------

# Statistical Summary
print("\nStatistical Summary:")
print(df.describe())

# Histogram
df.hist(figsize=(10, 8))
plt.show()

# Box Plot
df.boxplot(figsize=(12, 6))
plt.show()

# -----------------------------
# Bivariate Analysis
# -----------------------------

# Correlation Matrix
print("\nCorrelation:")
print(df.corr(numeric_only=True))

# Scatter Plot
plt.scatter(df["Glucose"], df["Outcome"])
plt.xlabel("Glucose")
plt.ylabel("Outcome")
plt.title("Glucose vs Outcome")
plt.show()