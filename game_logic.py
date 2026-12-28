import random
from ascii_art import STAGES

# List of secret words
WORDS = ["python", "git", "github", "snowman", "meltdown"]

# Maximum number of mistakes
MAX_MISTAKES = len(STAGES) - 1


def get_random_word():
    """Selects a random word from the list."""
    return random.choice(WORDS)


def display_game_state(mistakes, secret_word, guessed_letters):
    # Display the snowman stage for the current number of mistakes.
    print(STAGES[mistakes])

    # Build a display version of the secret word.
    display_word = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("Word:", display_word)
    print("Guessed letters:", ", ".join(guessed_letters))
    print("Mistakes:", mistakes, "/", MAX_MISTAKES)
    print()


def play_game():
    secret_word = get_random_word()
    guessed_letters = []
    mistakes = 0

    print("Welcome to Snowman Meltdown!")

    while mistakes < MAX_MISTAKES:
        display_game_state(mistakes, secret_word, guessed_letters)

        # Check if the word has been completely guessed.
        if all(letter in guessed_letters for letter in secret_word):
            break

        guess = input("Guess a letter: ").lower()

        # Validate the input.
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess in secret_word:
            print("Correct guess!")
        else:
            print("Wrong guess!")
            mistakes += 1

    # Display final game state.
    display_game_state(mistakes, secret_word, guessed_letters)

    # Check the result.
    if all(letter in guessed_letters for letter in secret_word):
        print("Congratulations! You saved the snowman!")
    else:
        print("Oh no! The snowman melted!")
        print("The secret word was:", secret_word)


if __name__ == "__main__":
    play_game()