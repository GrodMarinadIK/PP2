#########################################################################################################

'''
Problem 308: 506939. Bank Account Class
Create a class Account with owner and balance. 
Add methods deposit and withdraw. 
Withdrawals should not be allowed if the amount exceeds the current balance.

Input format
An initial balance B and a withdrawal amount W.

Output format
The new balance after withdrawal, 
or the string ’Insufficient Funds’ if W > B.
'''
#########################################################################################################

class Account:
    # setting default value to an owner because we don't really use it eventually
    def __init__(self, balance: int, owner: str = "Anonymous"): 
        self.balance = balance
        self.owner = owner
    
    def deposit(self, deposit: int):
        self.balance = self.balance + deposit
        
    def withdraw(self, withdraw: int):
        if (withdraw > self.balance):
            return "Insufficient Funds"
        else:
            self.balance = self.balance - withdraw
            return self.balance
        
balance_number, withdraw_number = map(int, input().split())
acc = Account(balance_number)
print(acc.withdraw(withdraw_number))