weight = int(input("Enter Weight In kg :"))
height = float(input("Enter Height In Meters :"))
square_height = height * height 
def bmi_calci(weight , square_height):
    return weight / square_height

bmi = bmi_calci(weight , square_height)
print(f"Your BMI Is {bmi}")
if bmi < 18.5:
    print("You Are UnderWeight!!")
elif 18.5 <= bmi < 25:
    print("Normal Weight!")
elif bmi>=25:
    print("You Are Overweight!")