# Gian Aceves 7/28/2026
# TCH115
# Dice Rolling Game

# The output of this program should look like:
# request the user for input to roll the dice
# if the user inputs a invaild message then return :Invalid choice!
# if the user inputs 'y' then roll the dice and display the result
# if the user inputs 'n' then exit the program and return : Thanks for playing!

# Example:
# Roll the dice? (y/n): y
# (5,1)

# import random is a module that allows you to generate random variables
import random

# While loop to prompt the user to roll the dice until they choose to exit
while True:
    # Prompt the user for input to roll the dice
    choice = input("Roll the dice? (y/n): ").lower()
    if choice == 'y':
        # Generate a random number for each dice roll
        dice_roll = random.randint(1, 6), (random.randint(1, 6))
        # Display the result of the dice roll
        print(f"You rolled a {dice_roll}")
    elif choice == 'n':
        print("Thanks for playing!")
        break
    else:
        print("Invalid choice!")
