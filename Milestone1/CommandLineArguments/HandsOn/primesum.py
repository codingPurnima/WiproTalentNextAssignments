import sys

def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

sum_prime = 0

for i in range(1, 11):
    num = int(sys.argv[i])
    if is_prime(num):
        sum_prime += num

print("Sum of prime numbers =", sum_prime)