import random
playing=True
num=str(random.randint(1,10))

print("Welcome to the number guessing game!")
print("The game will generate a number from 1 to 10.")
print("Guess the correct number and you win!\nThe game will only end if you win.")

while playing:
    guess=input("Guess the number: ")
    if guess==num:
        print("You win!")
        print("The correct number is",num)
        break
    else:
        print("Your guess is wrong. Guess again!")