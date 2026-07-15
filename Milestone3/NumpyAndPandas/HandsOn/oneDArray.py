import numpy as np

arr = np.array([1, 2, 3, 4, 5, 6])

print("Original Array:", arr)
print("Dimensions:", arr.ndim)
print("Shape:", arr.shape)

new_arr = arr.reshape(2, 3)

print("Reshaped Array:")
print(new_arr)