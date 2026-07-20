import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("Social_Network_Ads.csv")

# Display first 5 rows
print(df.head())

# Dataset information
print(df.info())

# Statistical summary
print(df.describe())

# Missing values
print(df.isnull().sum())

# Correlation
print(df.corr(numeric_only=True))

# Histogram
df.hist()
plt.show()

# Boxplot
df.boxplot()
plt.show()