#Sum of n natural Number  using function 
def function(n):
    if n == 1:
        return 1
    elif n==0:
        return 0
    return n + function(n-1)

number  =int(input("Enter Number :"))
print(f"{function(number)}")