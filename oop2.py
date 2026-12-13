import math 

class calculator:
    def __init__(self ,number ):
        self.cube = number * number * number 
        self.square = number *number 
        self.root = math.sqrt(number)

number_user = int(input("Enter Number !"))
ca = calculator(number_user)
print(f"Cube Of Number {ca.cube}")
print(f"Square Of Number {ca.square}")
print(f"Root Of Number {ca.root}")