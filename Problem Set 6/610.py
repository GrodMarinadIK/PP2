#########################################################################################################

'''
Problem 610: 514510. Count Truthy Numbers
Read an integer n and then n integers. 
Using map() with bool and sum(), count how many numbers are truthy (non-zero).

Input format
First line: integer n.
Second line: n integers.

Output format
A single integer: the count of non-zero numbers.

Examples
Input
5
0 1 2 0 3
Output
3
Input
3
0 0 0
Output
0


'''

#########################################################################################################
n = int(input())
# Читаем числа и превращаем их в инты
numbers = map(int, input().split())

# 1. map(bool, ...) превращает числа в True/False
# 2. sum(...) складывает их как 1 и 0
# И не забываем про срез [:n] через islice для красоты
import itertools
result = sum(map(bool, itertools.islice(numbers, n)))

print(result)