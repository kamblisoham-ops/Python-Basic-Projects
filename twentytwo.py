a =int(input("Enter Number :"))
b =int(input("Enter Number :"))
c =int(input("Enter Number :"))
d =int(input("Enter Number :"))

if (a>b and a>c and a>d):
    print(f"A is The Greatest Of All : {a}")
elif (b>a and b>c and b>d):
    print(f"B is The Greatest Of All : {b}")
elif (c>a and c>b and c>d):
    print(f"C is The Greatest Of All : {c}")
elif (d>a and d>b and d>c):
    print(f"D is The Greatest Of All : {d}")
else:
    print("Enter the correct number !")