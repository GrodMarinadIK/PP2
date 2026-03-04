#########################################################################################################

'''
Problem 606: 514506. All Non-Negative
Read an integer n and then n integers. 
Using all(), check whether every number is non-negative. Print Yes or No.

Input format
First line: integer n. 
Second line: n integers.

Output format
One line: Yes if all numbers are non-negative, otherwise No.

Examples
Input
5
0 1 2 3 4
Output
Yes
Input
3
-1 0 1
Output
No


'''

#########################################################################################################
import itertools
n = int(input())
# Читаем числа и ограничиваем их до n
numbers = map(int, input().split())

# Условие: число >= 0 (неотрицательное)
# Оборачиваем в islice для контроля количества, если хочешь быть перфекционистом

limited_numbers = itertools.islice(numbers, n)

if all(x >= 0 for x in limited_numbers):
    print("Yes")
else:
    print("No")