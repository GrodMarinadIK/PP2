#########################################################################################################

'''
Problem 511: 512518. Count Uppercase Letters
Read a string from the input. 
Using a character class or an equivalent regex construct, find all uppercase letters. 
Output the count of such characters.

Input format
A single line of text.

Output format
A single integer: the number of uppercase letters.

Examples
Input
Hello World
Output
2
Input
ALL CAPS
Output
7


'''

#########################################################################################################
import re

# Читаем строку
s = input()

# [A-Z] — любая заглавная латинская буква
pattern = r"[A-Z]"

# Находим все такие буквы и берем их количество
count = len(re.findall(pattern, s))

print(count)