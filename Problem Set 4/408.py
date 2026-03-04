#########################################################################################################

'''
Problem 408: 510709. Prime Numbers Range
Write a generator that yields prime numbers in a range from 1 to n.

Input format
An integer n.

Output format
All prime numbers up to n separated by spaces.

Examples
Input
10
Output
2 3 5 7
Input
2
Output
2
Input
1
Output



'''

#########################################################################################################

def prime_generator(n):
    if n < 2:
        return
    
    primes_cache = []
    
    for i in range(2, n + 1):
        is_prime = True
        limit = i**0.5 
        
        for p in primes_cache:
            if p > limit: # if reached sqrt(p) - then it's useless to carry on
                break
            if i % p == 0:
                is_prime = False
                break
        
        if is_prime:
            primes_cache.append(i)
            yield i

n = int(input())
print(*prime_generator(n))