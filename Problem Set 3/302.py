#########################################################################################################
""" 
Problem 302: 194007. Is a Number Usual?
You’re given a single integer number n, and you need to determine whether this number is usual or not. 
We call the number usual if the prime factors of this number are limited to 2, 3 and 5. 
If the given number is usual, print Yes; otherwise, print No.

Important: Solve the problem by implementing a function:

bool isUsual(int num)

Input format
Integer number n (2<=n<=10^8).

Output format
Print Yes if the number is usual; otherwise, print No.

"""
#########################################################################################################

def isUsual(n: int) -> bool:
    for factor in [2, 3, 5]:
        while n%factor == 0:
            n = n // factor
            
    return (n==1)

print("Yes" if isUsual(int(input())) else "No")    