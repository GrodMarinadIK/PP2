#########################################################################################################
'''
Problem 403: 510705. Divisibility Check
Define a function with a generator which can iterate the numbers, 
which are divisible by both 4 and 3, 
between 0 and a given range n.

Input format
An integer n.

Output format
Numbers divisible by both 3 and 4 
from 0 to n separated by spaces.

Examples
Input
50
Output
0 12 24 36 48
Input
12
Output
0 12

'''
#########################################################################################################

n = int(input())
last_divisible = (n // 12) * 12

for i in range(0, n + 1, 12):
    if i < last_divisible:
        print(i, end=" ")
    else:
        print(i, end="")