#########################################################################################################

'''
Problem 509: 512516. Count Three-Letter Words
Read a string from the input. 
Using regular expressions, count how many words in the string have length exactly 3, and output that count.

Input format
A single line of text (words separated by spaces).

Output format
A single integer: the number of words of length exactly 3.

Examples
Input
the cat and dog ran
Output
5
Input
one two three four
Output
2


'''

#########################################################################################################
import re

s = input()

# \b — граница слова (начало или конец)
# [a-zA-Z]{3} — ровно 3 буквы
# \b — снова граница
pattern = r"\b[a-zA-Z]{3}\b"

# Если в задаче под "словом" могут пониматься и цифры (типа "123"), 
# то лучше использовать \w: r"\b\w{3}\b"
count = len(re.findall(pattern, s))

print(count)