
import random

# List of words for the game
words = ["python", "computer", "program", "internet", "science"]

# Select a random secret word
secret_word = random.choice(words)

# Store correctly guessed letters
guessed_letters = set()

# Store incorrectly guessed letters
wrong_letters = set()

# Maximum incorrect attempts
max_attempts = 6

# ASCII Hangman stages
hangman_stages = [
    """
     +---+
     |   |
         |
         |
         |
    ========
    """,
    """
     +---+
     |   |
     O   |
         |
         |
    ========
    """,
    """
     +---+
     |   |
     O   |
     |   |
         |
    ========
    """,
    """
     +---+
     |   |
     O   |
    /|   |
         |
    ========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
         |
    ========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    /    |
    ========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
    ========
    """
]

print("Welcome to Hangman Word Guessing Game!")

# Main game loop
while len(wrong_letters) < max_attempts:

    print("\n" + hangman_stages[len(wrong_letters)])

    # Display guessed and hidden letters
    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("Word:", display_word)
    print("Guessed letters:", sorted(guessed_letters | wrong_letters))
    print("Remaining attempts:", max_attempts - len(wrong_letters))

    # Check whether the player has won
    if all(letter in guessed_letters for letter in secret_word):
        print("\nCongratulations! You guessed the word!")
        break

    # Get user input
    guess = input("Enter one letter: ").lower().strip()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Invalid input! Enter only one alphabet letter.")
        continue

    # Prevent duplicate guesses
    if guess in guessed_letters or guess in wrong_letters:
        print("You already guessed that letter. Try another!")
        continue

    # Check the guessed letter
    if guess in secret_word:
        guessed_letters.add(guess)
        print("Correct guess!")
    else:
        wrong_letters.add(guess)
        print("Wrong guess!")

else:
    print("\n" + hangman_stages[max_attempts])
    print("\nGame Over! You lost.")
    print("The correct word was:", secret_word)

print("\nThank you for playing!")

