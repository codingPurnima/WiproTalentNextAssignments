import pandas as pd

# Read dataset
df = pd.read_csv("data.csv")

# Select a numeric column
column = "Salary"      # Replace with your column name

# Calculate Q1, Q3 and IQR
Q1 = df[column].quantile(0.25)
Q3 = df[column].quantile(0.75)
IQR = Q3 - Q1

# Calculate lower and upper limits
lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR

# Detect outliers
outliers = df[(df[column] < lower_limit) | (df[column] > upper_limit)]

print("Lower Limit:", lower_limit)
print("Upper Limit:", upper_limit)

print("\nOutliers:")
print(outliers)