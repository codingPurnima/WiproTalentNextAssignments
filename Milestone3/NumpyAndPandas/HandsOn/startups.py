import pandas as pd

df = pd.read_csv("50_Startups.csv")

print("DataFrame:")
print(df)

print("\nStatistical Summary:")
print(df.describe())

print("\nCorrelation Coefficient:")
print(df.corr(numeric_only=True))