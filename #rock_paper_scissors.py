# Gian Aceves 7/28/2026
# TCH115
# Rock Paper Scissors Game

# The output of this program should look like:
# Player chooses rock, computer chooses paper
# Rock, paper, or scissors? (r/p/s): a
# Invalid choice!

# Rock, paper, or scissors? (r/p/s): r
# you chose (rock emoji 🪨)
# computer chose (paper emoji 📄)
# You lose
# Continue? (y/n): y

# Rock, paper, or scissors? (r/p/s): r
# you chose (paper emoji 📄)
# computer chose (scissors emoji ✂️)
# You lose
# Continue? (y/n): y

# Rock, paper, or scissors? (r/p/s): r
# you chose (scissors emoji ✂️)
# computer chose (paper emoji 📄)
# You win
# Continue? (y/n): n

import random
# random module is used to select a random choice for the computer
# key --> value
# 'r' --> rock emoji 🪨
# 'p' --> paper emoji 📄
# 's' --> scissors emoji ✂️

# Below refactoring was used to condesne the orignal block of code into
# smaller chunks that are easier to manage and maintain,
# this provides us the benifit of making the code more readable, maintainable, and easier to update in the future
ROCK = 'r'
PAPER = 'p'
SCISSORS = 's'
# we are now able to change the representation of the choices easily by modifying the emojis dictionary
emojis = {ROCK: '🪨', PAPER: '📄', SCISSORS: '✂️'}
# Dictionary to map choices to their corresponding emoji
choices = tuple(emojis.keys())


def get_user_choice():
    while True:
        user_choice = input('Rock, paper, or scissors? (r/p/s): ').lower()
        if user_choice in choices:
            return user_choice
        else:
            print("Invalid choice!")


def display_choices(user_choice, computer_choice):
    print(f'You chose {emojis[user_choice]}')
    print(f'Computer chose {emojis[computer_choice]}')


def determine_winner(user_choice, computer_choice):
    if user_choice == computer_choice:
        print("It's a tie")
    elif (
        (user_choice == ROCK and computer_choice == SCISSORS) or
        (user_choice == PAPER and computer_choice == ROCK) or
            (user_choice == SCISSORS and computer_choice == PAPER)):
        print("You win")
    else:
        print("You lose")


def play_game():
    while True:
        user_choice = get_user_choice()
        computer_choice = random.choice(choices)
        # Determine the outcome of the game

        display_choices(user_choice, computer_choice)

        determine_winner(user_choice, computer_choice)
        # Get the computer's choice

        continue_choice = input("Continue? (y/n): ").lower()
        if continue_choice == 'n':
            print("Thanks for playing!")
            break


play_game()
# line 85 logic error found never even called play_game() so nothing ever ran
# but also no error appeared , took me 40 minutes to figure this out .
