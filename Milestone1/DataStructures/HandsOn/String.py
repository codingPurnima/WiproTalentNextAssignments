# Python program to perform all string operations

# 1. Count uppercase and lowercase letters
s1 = "Hello World PYTHON"

upper = 0
lower = 0

for ch in s1:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1

print("String:", s1)
print("Uppercase letters:", upper)
print("Lowercase letters:", lower)

# 2. Check whether a string is palindrome
s2 = "madam"

if s2 == s2[::-1]:
    print("\nPalindrome")
else:
    print("\nNot a Palindrome")

# 3. Return n copies of the first 2 characters (n = length of string)
s3 = "Python"
result1 = s3[:2] * len(s3)

print("\nOriginal String:", s3)
print("Result:", result1)

# 4. Remove 'x' from first and/or last character
s4 = "xHellox"

if s4.startswith('x'):
    s4 = s4[1:]
if s4.endswith('x'):
    s4 = s4[:-1]

print("\nString after removing x from ends:", s4)

# 5. Return n repetitions of the last n characters
s5 = "Python"
n = 3

result2 = s5[-n:] * n

print("\nOriginal String:", s5)
print("n =", n)
print("Result:", result2)