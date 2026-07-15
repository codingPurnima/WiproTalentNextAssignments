import pandas as pd

cars = pd.read_csv("cars.csv")

print("First 10 Rows:")
print(cars.head(10))

print("\nComplete DataFrame:")
print(cars)

print("\nLast 5 Rows:")
print(cars.tail())

print("\nMeta Information:")
print(cars.info())