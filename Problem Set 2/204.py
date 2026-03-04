###############################################################################
""" 
Problem 204: 421465. Positive Numbers
Given a sequence consisting of n integers, write a program that outputs the count of the positive numbers in this sequence.

Input format
The first line contains an integer n (1<=n<=10^{5}) — the amount of integers. 
The next line contains n integers a_{i} (-10^{9} <= a_{i} <= 10^{9}) — elements of the sequence.

Output format
Single integer — the count of positive numbers.
"""


###############################################################################
n = input()
numbers = map(int, input().split())

# Считаем сумму единиц для каждого x > 0
result = sum(1 for x in numbers if x > 0)
print(result)
