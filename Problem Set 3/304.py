#########################################################################################################

'''
Problem 304: 506932. String Upper-Case Class
Define a class named StringHandler which has two methods: 
getString to accept a string from console input using input() and 
printString to print the string in upper case.

Input format
A single string s.

Output format
The string s converted to all uppercase characters.
'''
#########################################################################################################

class StringHandler:
    def __init__(self):
        self.data = ""
    
    def getString(self):
        self.data = input()
        
    def printString(self):
        print(self.data.upper())
        
handler = StringHandler()
handler.getString()        # input
handler.printString()      # print