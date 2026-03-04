#########################################################################################################
"""
Problem 301: 74803. Valid Number
Given an integer number n, write a function for checking whether this number is valid. 
A valid number is one consisting of even digits only.

Input format
One integer — n (1<=n<=10^{10}).

Output format
If the number is valid, print Valid; otherwise, print Not valid.
"""
#########################################################################################################

def isValid(n: int) -> bool:
    while (n>0):
        if ((n%10)%2==0): 
            n = n//10
            continue
        else: 
            return False
    return True

print("Valid" if isValid(int(input())) else "Not valid")