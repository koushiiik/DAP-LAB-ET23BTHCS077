# Guess the number game
import random

number = random.randint(1, 100)
attempts = 0

print("Guess a number between 1 and 100")

while True:
    guess = int(input("Enter your guess: "))
    attempts = attempts + 1

    if guess < number:
        print("Too low! Try again")
    elif guess > number:
        print("Too high! Try again")
    else:
        print("You guessed it in", attempts, "attempts!")
        break
