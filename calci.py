number1 =int(input("Enter First Number :"))
number2 =int(input("Enter Second Number :"))
print(""" Select One Operation Of The Following :
             + For Addition
             - For Subtraction
             / For Division
             x For Multiplication""")
operation =input("Enter The Symbol Of The Selected Operation :")
if operation== "+":
    def add(num1 , num2):
        return num1 +num2 
    addition = add(number1 , number2)
    print(f"Addition Is :{addition}")
elif operation== "x":
    def mul(num1 , num2):
        return num1 *num2 
    addition = mul(number1 , number2)
    print(f"Addition Is :{addition}")
elif operation== "-":
    def sub(num1 , num2):
        return num1 -num2 
    addition = sub(number1 , number2)
    print(f"Addition Is :{addition}")
elif operation== "/":
    def div(num1 , num2):
        return num1 / num2 
    addition = div(number1 , number2)
    print(f"Addition Is :{addition}")
else:
    print("Enter All The Requirements Correctly!")
