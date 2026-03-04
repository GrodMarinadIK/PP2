#########################################################################################################

'''
Submit a solution for 303-393933. String calculator with functions.
Full score:	100
Time limit:	1 s
Real time limit:	5 s
Memory limit:	256M

Problem 303: 393933. String calculator with functions.
Calculate the result of the sum, subtraction, or multiplication of two numbers, 
but digits are given as triplets of uppercase English characters. 
For example, ONETWOSEV will be equal to 127. 
And you should print the answer in the same way as the given numbers, using triplets of characters.

Input format
You’re given a string s consisting only of uppercase English letters, 
denoting the expression you need to calculate.

Output format
Output the result of the given expression using triplets of letters.
'''
#########################################################################################################

# We should find an arithemtical operator firstly - so we can 

fromTriplets = {"ZER": 0, "ONE": 1, "TWO": 2, "THR": 3, "FOU": 4, "FIV": 5, "SIX": 6, "SEV": 7, "EIG": 8, "NIN": 9}
toTriplets   = {0: "ZER", 1: "ONE", 2: "TWO", 3: "THR", 4: "FOU", 5: "FIV", 6: "SIX", 7: "SEV", 8: "EIG", 9: "NIN"}

def stringCalculator(s: str) -> str:
    # Firstly we want to understand where the operator is:
    op = ""
    idx = -1
    for char in "+-*":
        idx = s.find(char)
        if idx != -1:
            op = char
            break
    # Then we want to split this s string to left side and right side (we split them according to operator)
    left_side = s[:idx]
    right_side = s[(idx+1):]
    
    # left side to number
    val1 = 0
    n1 = len(left_side) // 3
    for i in range(0, len(left_side), 3):
        triplet = left_side[i:i+3]
        val1 += fromTriplets[triplet] * (10 ** (n1 - 1))
        n1 -= 1
        
    # right side to number 
    val2 = 0
    n2 = len(right_side) // 3
    for i in range(0, len(right_side), 3):
        triplet = right_side[i:i+3]
        val2 += fromTriplets[triplet] * (10 ** (n2 - 1))
        n2 -= 1
    
    # finding result
    if op == '+': res = val1 + val2
    elif op == '-': res = val1 - val2
    else: res = val1 * val2
    
    # Converting Answer to str triplets
    result_str = ""
    s_res = str(res)
    for char in s_res:
        if char == "-":
            result_str += "-"
        else:
            result_str += toTriplets[int(char)]
            
    return result_str

print(stringCalculator(input()))