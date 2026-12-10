
import random

computer = random.choice([1, -1, 0])

you = input("Enter s for Snake, w for Water, g for Gun: ")

youDict = {
    "s": 1,
    "w": -1,
    "g": 0
}

reverseDict = {
    1: "Snake",
    -1: "Water",
    0: "Gun"
}

you = youDict[you]

print("You chose:", reverseDict[you])
print("Computer chose:", reverseDict[computer])

if computer == you:
    print("It's a Draw!")

elif (computer == -1 and you == 1) or (computer == 1 and you == 0) or (computer == 0 and you == -1):
    print("You Win!")

else:
    print("Computer Wins!")
