###############################################################################
"""
Problem 216: 195728. Newbie.
The element of the array is called a 'newbie' if there was no same element in the array before.

For every element of the array, print “YES” if it is a newbie, and “NO” otherwise.

Input format
The first line of input contains an integer n,
(1<=n<=10^{4}). The next line contains n integers — elements of the array a,
(1<=a_{i}<=10^{6}).

Output format
For every element of the array, print “YES” if it is a newbie, and “NO” otherwise.


"""
###############################################################################

n = int(input()) # number of elements
numbers = list(map(int, input().split())) # array of integers
seen = set()
for i in range(n):
    if numbers[i] in seen:
        print("NO")
    else:
        print("YES")
        seen.add(numbers[i])
