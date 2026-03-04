#########################################################################################################

'''
Problem 310: 506943. Student Details

Define a class Person with:
A constructor that takes name and stores it as an attribute

Define a child class Student that inherits from Person with:
A constructor that takes name and gpa, 
calls the parent constructor using super(), 
and stores gpa as an additional attribute

A display() method that prints the student’s information in the format: Student: [name], GPA: [gpa]


Input format
A string name and a float gpa.

Output format
The string: Student: [name], GPA: [gpa]

Examples:
Input
Aman 3.5
Output
Student: Aman, GPA: 3.5

Input
Bob 4.0
Output
Student: Bob, GPA: 4.0

'''
#########################################################################################################

class Person:
    def __init__(self, name: str):
        self.name = name
        
class Student(Person):
    def __init__(self, name: str, gpa: float):
        super().__init__(name)
        self.gpa = gpa
    
    def display(self):
        print(f"Student: {self.name}, GPA: {self.gpa}")


data = input().split()
name = data[0]
gpa = data[1]

s = Student(name, gpa)
s.display()