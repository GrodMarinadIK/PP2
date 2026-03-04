#########################################################################################################
'''
Problem 311: 506945. Pair Addition
Define a Pair class with two integer values (a and b). 
Create a method add that takes another Pair object and returns their sum.

Input format
Four integers a_1, a_1, a_2, b_2
.

Output format
The sum in the format: Result: [a_sum] [b_sum]

Examples:
Input
1 2 3 4
Output
Result: 4 6

Input
0 0 1 1
Output
Result: 1 1

'''
#########################################################################################################

class Pair:
    def __init__(self, a: int, b: int):
        self.a = a
        self.b = b
    
    def add(self, other_pair: 'Pair'):
        return f"Result: {self.a + other_pair.a} {self.b + other_pair.b}"
    
a_1, b_1, a_2, b_2 = map(int, input().split())
pair1 = Pair(a_1, b_1)
pair2 = Pair(a_2, b_2)
print(pair1.add(pair2))
