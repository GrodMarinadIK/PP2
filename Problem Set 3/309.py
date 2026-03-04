#########################################################################################################

'''
Problem 309: 506942. Circle Area
Define a Circle class that takes a radius. 
Implement an area method. Use pi = 3.14159.

Input format
An integer r.

Output format
The area of the circle formatted to 2 decimal places.
'''
#########################################################################################################

class Circle:
    def __init__(self, r: int):
        self.r = r
    
    def area(self, pi: float = 3.14159):
        area = pi * (self.r ** 2)
        return area
    
radius = int(input())
circle1 = Circle(radius)
area1 = circle1.area()
print(f"{area1:.2f}")