#########################################################################################################

'''
Problem 602: 514502. Count Even Numbers
Read an integer n and then n integers. 
Using filter(), keep only even numbers and output how many there are.

Input format
First line: integer n. 
Second line: n integers.

Output format
A single integer: the number of even elements.

Examples
Input
5
1 2 3 4 5
Output
2
Input
4
2 4 6 8
Output
4


'''

#########################################################################################################
import itertools

n = int(input())

# Делаем поток чисел
all_numbers = map(int, input().split())

# Ставим ограничитель (если вдруг ввели больше n)

limited_numbers = itertools.islice(all_numbers, n)

# Фильтруем: оставляем только четные
evens = filter(lambda x: x % 2 == 0, limited_numbers)

# Считаем, сколько их там. 
# В Python у итератора нельзя просто спросить len(), 
# поэтому мы либо превращаем в список, либо суммируем единички.
result = len(list(evens))

print(result)