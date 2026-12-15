n =int(input("enter number :"))
table = [n*1 for i in range (1 , 11)]
with open("table1.txt" , "a")as f:
    f.write(f"Table of {n}:{str(table)}\n")