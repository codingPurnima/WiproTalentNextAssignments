import numpy as np

arr = np.array([[1, 2, 3],
                [4, 5, 6],
                [7, 8, 9]])

print("Array:")
print(arr)

print("Number of Dimensions:", arr.ndim)
print("Shape:", arr.shape)

print("First Row:", arr[0])
print("Second Column:", arr[:, 1])
print("2x2 Subarray:")
print(arr[:2, :2])