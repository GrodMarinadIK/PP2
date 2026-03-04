#########################################################################################################
'''
Problem 313: 506940. Filter Primes via Lambda
Given a list of numbers, use a lambda expression and 
the filter() function to create a new list containing only the prime numbers. 
If no primes are found, output No primes.

Input format
A line of space-separated integers.

Output format
A line of space-separated prime numbers, or No primes if none are found.

Examples:

Input
1 2 3 4 5
Output
2 3 5

Input
10 11 12 13
Output
11 13

'''
#########################################################################################################

def is_prime(n):
    if n < 2: return False
    if n == 2: return True # 2 is a prime number
    if n % 2 == 0: return False # every even number except 2 is a prime number
    
    # Check only odd numbers
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True

numbers = list(map(int, input().split()))

primes = list(filter(lambda x: is_prime(x), numbers))
if primes:
    print(*(primes))    
else:
    print("No primes")