# Python program to perform all set operations

# Create a set
s = {10, 20, 30, 40, 50}
print("Original Set:", s)

# 1. Remove a given item from the set
item = 30
if item in s:
    s.remove(item)
    print("\nSet after removing", item, ":", s)
else:
    print("\nItem not found in the set.")

# Create two sets for union and intersection
set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}

# 2. Create intersection of sets
intersection_set = set1.intersection(set2)
print("\nIntersection of sets:", intersection_set)

# 3. Create union of sets
union_set = set1.union(set2)
print("Union of sets:", union_set)

# 4. Find maximum and minimum value in a set
print("\nMaximum value in union set:", max(union_set))
print("Minimum value in union set:", min(union_set))