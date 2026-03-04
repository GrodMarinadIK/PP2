#########################################################################################################

'''
Problem 518: 512526. Literal Pattern Count
Read two lines: a string S and a pattern P that may contain regex metacharacters (e.g. ., *). 
Using re.escape() to treat P as a literal, count how many times P appears in S. 
Output the count.

Input format
First line: string S. 
Second line: pattern P (to be used as literal).

Output format
A single integer: the number of literal occurrences of P in S.

Examples
Input
a.b.c.d
.
Output
3
Input
***
*
Output
3


'''

#########################################################################################################
import re

# 1. Читаем строку S и паттерн P
s = input()
p = input()

# 2. Экранируем P, чтобы он стал "просто текстом"
# Если p = ".", то escaped_p станет "\."
escaped_p = re.escape(p)

# 3. Находим все вхождения и считаем их
matches = re.findall(escaped_p, s)

print(len(matches))