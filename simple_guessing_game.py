# Simple Number Guessing Game
# Building on the concepts from name.py

import random

# Variables (like in your name.py file)
secret_number = random.randint(1, 10)  # Random number between 1-10
player_guess = 0
attempts = 0
max_attempts = 3

# String messages (like your string variable)
welcome_message = "Welcome to the Number Guessing Game!"
prompt_message = "Guess a number between 1 and 10: "
win_message = "Congratulations! You guessed it!"
lose_message = "Game Over! The number was: "

# Boolean variable (like your Boolean variable)
game_won = False

print(welcome_message)
print("=" * 40)

# Main game loop
while attempts < max_attempts and not game_won:
    try:
        # Get player input
        player_guess = int(input(prompt_message))
        attempts += 1
        
        # Check the guess
        if player_guess == secret_number:
            print(win_message)
            game_won = True
        elif player_guess < secret_number:
            print("Too low! Try again.")
        else:
            print("Too high! Try again.")
            
        # Show attempts remaining
        if not game_won and attempts < max_attempts:
            remaining = max_attempts - attempts
            print(f"Attempts remaining: {remaining}")
            
    except ValueError:
        print("Please enter a valid number!")
        continue

# Game result
if not game_won:
    print(lose_message + str(secret_number))

print("Thanks for playing!")
