# Python program to perform all tuple operations

# Tuple for operations
t = (10, 20, 30, 40, 50, 60, 70, 80)

# 1. Print the fourth element from first and fourth from last
print("Tuple:", t)
print("Fourth element from first:", t[3])
print("Fourth element from last:", t[-4])

# 2. Check whether an element exists in tuple or not
element = 50
if element in t:
    print(f"\n{element} exists in the tuple.")
else:
    print(f"\n{element} does not exist in the tuple.")

# 3. Convert list into a tuple
lst = [1, 2, 3, 4, 5]
tuple_from_list = tuple(lst)
print("\nList:", lst)
print("Converted Tuple:", tuple_from_list)

# 4. Find index of an item in tuple
item = 60
if item in t:
    print(f"\nIndex of {item} is:", t.index(item))
else:
    print(f"\n{item} not found in the tuple.")

# 5. Replace the last value of tuples in a list with 100
list_of_tuples = [(10, 20, 30), (40, 50, 60), (70, 80, 90)]

new_list = []
for tup in list_of_tuples:
    new_tup = tup[:-1] + (100,)
    new_list.append(new_tup)

print("\nOriginal List of Tuples:")
print(list_of_tuples)

print("Modified List of Tuples:")
print(new_list)