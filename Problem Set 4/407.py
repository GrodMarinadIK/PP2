#########################################################################################################

'''
Problem 407: 510708. Reverse Iterator
Create an iterator class Reverse that takes a string and iterates through it backwards.

Input format
A string S

Output format
The string S printed in reverse using the iterator class.

Examples
Input
hello
Output
olleh
Input
world
Output
dlrow
Input
Python
Output
nohtyP


'''

#########################################################################################################

class Reverse:
    def __init__(self, data):
        self.data = data
        self.index = len(data) - 1 # to begin from the end

    def __iter__(self):
        return self

    def __next__(self):
        if self.index < 0: # to limit the bounds
            raise StopIteration
        
        char = self.data[self.index]
        self.index -= 1
        return char

# reading input
s = input()

# Creating an instance of iterator and using it in for-loop
rev_iter = Reverse(s)
for char in rev_iter:
    print(char, end="")
print() 