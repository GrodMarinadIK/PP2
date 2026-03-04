#########################################################################################################

'''
Problem 516: 512524. Extract Name and Age
Read a single line in the format Name: X, Age: Y, where X and Y are non-empty strings (name and number). 
Using capturing groups in a regex, extract X and Y. 
Output them on one line: X Y.

Input format
One line: Name: X, Age: Y.

Output format
One line: X Y (name and age separated by space).

Examples
Input
Name: Alice, Age: 25
Output
Alice 25
Input
Name: Bob, Age: 30
Output
Bob 30


'''

#########################################################################################################
import re

# Читаем строку
s = input()

# Паттерн: 
# Name: (.*?), — ищем Name:, а потом (группа 1) до первой запятой
# Age: (.*) — ищем Age:, а потом (группа 2) всё до конца
pattern = r"Name:\s*(.*),\s*Age:\s*(.*)"

match = re.search(pattern, s)

if match:
    # .group(1) — это то, что попало в первые скобки (имя)
    # .group(2) — это то, что попало во вторые скобки (возраст)
    print(f"{match.group(1)} {match.group(2)}")