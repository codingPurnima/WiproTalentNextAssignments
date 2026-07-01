# Python program to perform all dictionary operations

# 1. Add a key and value to an existing dictionary
d = {"a": 10, "b": 20, "c": 30}
print("Original Dictionary:", d)

d["d"] = 40
print("After Adding Key-Value:", d)

# 2. Concatenate dictionaries into a new one
d1 = {"x": 1, "y": 2}
d2 = {"z": 3, "w": 4}
new_dict = {**d1, **d2}
print("\nConcatenated Dictionary:", new_dict)

# 3. Check if a key exists in a dictionary
key = "b"
if key in d:
    print(f"\nKey '{key}' exists in dictionary.")
else:
    print(f"\nKey '{key}' does not exist in dictionary.")

# 4. Iterate over dictionary
print("\nKeys:")
for k in d:
    print(k)

print("\nValues:")
for v in d.values():
    print(v)

print("\nKeys and Values:")
for k, v in d.items():
    print(k, ":", v)

# 5. Prepare a dictionary with keys 1 to 15 and values as their squares
square_dict = {}
for i in range(1, 16):
    square_dict[i] = i * i
print("\nDictionary of Squares:")
print(square_dict)

# 6. Sum all integer values in a dictionary
total = sum(square_dict.values())
print("\nSum of all values in square_dict:", total)