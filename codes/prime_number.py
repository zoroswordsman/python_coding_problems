# Print all prime numbers in a range
import math


def is_prime(num):
    if num<=1:
        return False
    for i in range(2, int(math.sqrt(num)) + 1):
        if num % i == 0:
            return False
    return True

def prime_in_range(start,end):
    for num in range(start, end+1):
        if is_prime(num):
            print(num)

result=prime_in_range(10, 50)
print(result)
