# Gian Aceves 7/28/2026
# TCH115
# Number Guessing Game
# The output of this program should look like:
# Guess a number between 1 and 100:a
# Please return a valid number
# Guess a number between 1 and 100: 50
# Too high!
# Guess a number between 1 and 100: 25
# Too high!
# Guess a number between 1 and 100: 10
# Too high!
# Guess a number between 1 and 100: 5
# Too low!
# Guess a number between 1 and 100:8
# Congratulations! You guessed the number.

import random

# Generate a random number that the program will ask the user to guess
# (the program will generate a random number between 1 and 100 for the user to guess)
number_to_guess = random.randint(1, 100)

# Prompt the user to guess the number until they guess correctly
while True:
    guess = input("Guess a number between 1 and 100:")
    # check if the input is a valid number
    if not guess.isdigit():
        print("Please return a valid number")
    # invalid input, continue the loop
        continue
    guess = int(guess)
    if guess < number_to_guess:
        # number is to low
        print("Too low!")
    elif guess > number_to_guess:
        # number is too high
        print("Too high!")
    else:
        # number is correct
        print("Congratulations! You guessed the number.")
        break
