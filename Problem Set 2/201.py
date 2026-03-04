###############################################################################
""" 
Problem 201: 72772. Leap Year
It is required to determine whether a given year is leap. 
A year is leap if it is divisible by 4, but not by 100, or if it is divisible by 400.

Input format
A single number representing the year (1<= year <= 30000).

Output format
Output YES or NO

"""
###############################################################################

year = int(input())
if (year % 4 == 0 and not year % 100==0) or (year % 400 == 0200):
    print("YES")
else: 
    print("NO")  