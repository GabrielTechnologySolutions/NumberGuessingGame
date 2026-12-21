import random

def guess_number_game():
    print("Welcome to the Number Guessing Game!")
    print("I am thinking of a number between 0 and 10.")
    
    # Generate a random number between 0 and 10
    secret_number = random.randint(0, 10)
    
    attempts = 0
    while True:
        try:
            # Ask the player to input their guess
            guess = int(input("What's your guess? "))
            
            # Check if the guess is within the valid range
            if guess < 0 or guess > 10:
                print("Please choose a number between 0 and 10.")
                continue
            
            attempts += 1
            
            # Check if the guess is correct
            if guess < secret_number:
                print("The secret number is higher.")
            elif guess > secret_number:
                print("The secret number is lower.")
            else:
                print(f"Congratulations! You guessed the number {secret_number} in {attempts} attempts.")
                break
        except ValueError:
            print("Please enter a valid number.")

# Start the game
guess_number_game()