#########################################################################################################

'''
Problem 306: 506935. Rectangle Subclass
Create a class Rectangle that inherits from Shape. 
It should take length and width as arguments. 
Override the area method to return length * width
.

Input format
Two integers: length and width.

Output format
The area of the rectangle.
'''
#########################################################################################################

class Shape:
    def __init__(self):
        pass
    
    def area(self) -> int:
        return 0
    
class Rectangle(Shape):
    def __init__(self, length: int, width: int):
        super().__init__()
        self.length = length
        self.width = width
        
    def area(self) -> int:
        return self.length * self.width
    
inputData = list(map(int, input().split()))
length = inputData[0]
width = inputData[1]

rectangle = Rectangle(length, width)
print(rectangle.area())

