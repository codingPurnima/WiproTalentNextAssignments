import pandas as pd

# Load the dataset
df = pd.read_csv("melb_data.csv")

# Display first 5 rows
print("First 5 Rows:")
print(df.head())

# -------------------------------
# Handle Inappropriate Data
# -------------------------------
# Remove duplicate rows
df = df.drop_duplicates()

# -------------------------------
# Handle Missing Data
# -------------------------------
# Fill missing numerical values with mean
num_cols = df.select_dtypes(include=["int64", "float64"]).columns

for col in num_cols:
    df[col].fillna(df[col].mean(), inplace=True)

# Fill missing categorical values with mode
cat_cols = df.select_dtypes(include=["object"]).columns

for col in cat_cols:
    df[col].fillna(df[col].mode()[0], inplace=True)

# -------------------------------
# Handle Categorical Data
# -------------------------------
# Convert categorical columns into numeric values
df = pd.get_dummies(df, drop_first=True)

# -------------------------------
# Display Processed Data
# -------------------------------
print("\nProcessed Data:")
print(df.head())

print("\nDataset Information:")
df.info()