import random
tries = 5
rand = random.randint(0,10)
while tries >0:
    num = int(input("Guess the number"))
    tries = tries -1
    print(f"You have {tries} tries left")
    if rand == num:
        print (f"you guessed it correctly it was {rand}")
        break
else:
    print("You lost the game. The number was",rand)

