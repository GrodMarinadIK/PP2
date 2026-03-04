###############################################################################
"""
Problem 219: 76938.Aida and korean serials
Aida is a very good girl, but there is one thing, she is fond of doramas (Korean TV serials). 
Every day she watches several episodes of some dorama. 
For each dorama, print how many episodes of this dorama in total she watched in n days. 
Output the doramas and the number of episodes (print doramas in lexicographical order )

Input format
First line contains the number of days n <= 100 
Next n lines contain one string s and one integer number k, 
where s - name of the dorama (s.size() < 30) and k - number of episodes.

Output format
In each line print name of the dorama and numbers of episodes(print doramas in lexicographically order)

Examples

"""
###############################################################################
n = int(input())
kdramas = dict()
for i in range(n):
    data = input().split()
    kdramas[data[0]] = kdramas.get(data[0], 0) + int(data[1])
    
for name, episodes in sorted(kdramas.items()):
    print(f"{name} {episodes}")
    
