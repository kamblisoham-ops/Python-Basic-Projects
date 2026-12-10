#Converts Celsius TO fahrenheit 
def con(celsius):
    fah = (celsius*9/5)+32
    return fah

c = int(input("Enter Celsius :"))
conversion = con(c)
print(conversion)