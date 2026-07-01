def sum_list(numbers):
    return sum(numbers)

# Example
print(sum_list([1, 2, 3, 4, 5]))

def reverse_string(s):
    return s[::-1]

# Example
print(reverse_string("Python"))

def factorial(n):
    if n == 0 or n == 1:
        return 1
    fact = 1
    for i in range(2, n + 1):
        fact *= i
    return fact

# Example
print(factorial(5))

def count_case(s):
    upper = 0
    lower = 0

    for ch in s:
        if ch.isupper():
            upper += 1
        elif ch.islower():
            lower += 1

    print("Uppercase letters:", upper)
    print("Lowercase letters:", lower)

# Example
count_case("Hello PYTHON")

def print_even(numbers):
    for num in numbers:
        if num % 2 == 0:
            print(num)

# Example
print_even([1, 2, 3, 4, 5, 6, 7, 8])

def is_prime(n):
    if n <= 1:
        return False

    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False

    return True

# Example
num = 17
if is_prime(num):
    print(num, "is a prime number")
else:
    print(num, "is not a prime number")