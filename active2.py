import random
print("Welcome to number gussing game")
cc=random.randint(1,20)
userchoice=int(input("guess a number between 1 to 20: "))
if userchoice==cc:
    print("you win")
else:
    print("you lost")
    print("computer choice=",cc)