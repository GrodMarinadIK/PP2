#########################################################################################################

'''
Problem 305: 506934. Shape and Square Area
Define a class Shape with a method area that returns 0. 
Define a subclass Square that inherits from Shape. 
The Square class should have a length attribute and override the area method to return length^{2}
.

Input format
An integer n representing the length of a square.

Output format
The area of the square.
'''
#########################################################################################################

class Shape:
    def __init__(self):
        pass
    
    def area(self) -> int:
        return 0
    
class Square(Shape):
    def __init__(self, length: int):
        super().__init__()
        self.length = length
        
    def area(self) -> int:
        return self.length ** 2
    
n = int(input())

square = Square(n)
print(square.area())