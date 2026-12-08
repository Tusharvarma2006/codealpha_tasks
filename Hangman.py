
import random

# Hangman Game
# Task 1 - Internship Assignment

def play_hangman():

    # Predefined list of 5 words
    words = ["python", "computer", "coding", "program", "gaming"]

    # Randomly select a word
    secret_word = random.choice(words)

    guessed_letters = []
    incorrect_guesses = 0
    max_attempts = 6

    print("\n================================")
    print("       WELCOME TO HANGMAN")
    print("================================")
    print("Guess the hidden word one letter at a time.")
    print("You have 6 incorrect guesses allowed.")

    # Main game loop
    while incorrect_guesses < max_attempts:

        # Display current word
        display_word = ""

        for letter in secret_word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print("\nWord:", display_word)
        print("Incorrect guesses:", incorrect_guesses,
              "/", max_attempts)

        # Check winning condition
        if all(letter in guessed_letters for letter in secret_word):
            print("\nCongratulations! You won!")
            print("The correct word was:", secret_word)
            return

        # Get player input
        guess = input("Enter a letter: ").lower()

        # Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input! Enter only one alphabet.")
            continue

        # Check repeated guesses
        if guess in guessed_letters:
            print("You already guessed this letter!")
            continue

        guessed_letters.append(guess)

        # Check the guessed letter
        if guess in secret_word:
            print("Correct guess!")
        else:
            incorrect_guesses += 1
            print("Wrong guess!")

    # Losing condition
    print("\nGAME OVER!")
    print("You have used all 6 incorrect guesses.")
    print("The correct word was:", secret_word)


# Start the game
play_hangman()
