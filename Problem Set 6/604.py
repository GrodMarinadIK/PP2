#########################################################################################################

'''
Problem 604: 514504. Dot Product
Read an integer n, then two arrays A and B of length n. 
Using zip(), compute and output the dot product $\Sigma A_i \cdot B_i$.

Input format
First line: integer n. 
Second line: n integers of A.
Third line: n integers of B.

Output format
A single integer: the dot product of the two arrays.

Examples
Input
3
1 2 3
4 5 6
Output
32
Input
1
7
8
Output
56

'''

#########################################################################################################
# n = int(input())
# # Ограничиваем срезом [:n], как мы договаривались
# vector1 = list(map(int, input().split()))[:n]
# vector2 = list(map(int, input().split()))[:n]

# # Вариант 1: Через цикл (как ты начал)
# dot_product = 0
# for a, b in zip(vector1, vector2):
#     dot_product += a * b

# print(dot_product)


n = int(input())
print(sum(a * b for a, b in zip(list(map(int, input().split()))[:n], list(map(int, input().split()))[:n])))