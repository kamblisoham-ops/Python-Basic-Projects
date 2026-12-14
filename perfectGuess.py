import random 
n = random.randint(1 , 100)
guess = 0
number = 0
while (number!=n):
    guess =guess +1
    number = int(input("Enter number"))
    if(number > n):
        print("Lower Number Please")
    elif(number < n):
        print("Higher Number Please")


print(f"You Guessed Correct Number In {guess}Guesses")