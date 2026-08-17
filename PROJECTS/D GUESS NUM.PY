# 1. Number Guessing Game
import random
guessnum = random.randrange(1,101)
num = int(input("ENTER YOUR GUESS : "))
attempt = 1
while num != guessnum:
    if num>guessnum:
        print("TOO HIGH")
    else:
        print("TOO LOW")
    num = int(input("ENTER YOUR GUESS : "))
    attempt+=1
print("CORRECT")
if attempt==1:
    print("YOU GUESSED CORRECTLY IN THE FIRST ATTEMPT")
else:
    print("YOU GUESSED CORRECTLY IN {} ATTEMPTS".format(attempt))    