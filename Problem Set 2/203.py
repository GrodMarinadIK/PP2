###############################################################################
""" 
Problem 203: 421470. Sum of Numbers
Given a sequence consisting of n integers, write a program that finds the sum of all elements.

Input format
The first line contains an integer n (1<= n<= 10^{5}) — the amount of integers. 
The next line contains n integers a_{i} (-10^{9} <= a_{i} <= 10^{9}) — elements of the sequence.

Output format
Single number — the sum of all elements.
"""


###############################################################################

n = int(input())
# Считываем все числа в список
data = list(map(int, input().split()))

total_sum = 0
for i in range(n):
    total_sum += data[i]

print(total_sum)