###############################################################################
""" 
Problem 202: 72778. Sum
In this task, you should find the sum of all numbers from 1 to n.

Input format
Given the positive integer n (1<= n <= 1000). 

Output format
Output the sum.
"""


###############################################################################
n = int(input())
sum = (n * (n+1) // 2)
print(sum)