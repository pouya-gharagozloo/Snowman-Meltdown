import random
from ascii_art import STAGES

WORDS = ["python", "git", "github", "snowman", "meltdown"]

MAX_MISTAKES = len(STAGES) - 1


def get_random_word():
    return random.choice(WORDS)


def display_game_state(mistakes, secret_word, guessed_letters):
    print("\n" + "=" * 35)
    print("       SNOWMAN MELTDOWN")
    print("=" * 35)

    print(STAGES[mistakes])

    display_word = " ".join(
        letter if letter in guessed_letters else "_"
        for letter in secret_word
    )

    print("Word:            ", display_word)
    print("Guessed letters: ", ", ".join(guessed_letters))
    print("Mistakes:        ", mistakes, "/", MAX_MISTAKES)
    print("=" * 35)


def play_game():
    secret_word = get_random_word()
    guessed_letters = []
    mistakes = 0

    print("\nWelcome to Snowman Meltdown!")

    while mistakes < MAX_MISTAKES:

        display_game_state(mistakes, secret_word, guessed_letters)

        if all(letter in guessed_letters for letter in secret_word):
            break

        guess = input("\nGuess a letter: ").lower().strip()

        # Input validation
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter exactly one alphabetical letter.")
            continue


        if guess in guessed_letters:
            print("You already guessed that letter!")
            continue

        guessed_letters.append(guess)

        if guess in secret_word:
            print("Correct guess!")
        else:
            print("Wrong guess!")
            mistakes += 1

    display_game_state(mistakes, secret_word, guessed_letters)

    if all(letter in guessed_letters for letter in secret_word):
        print("Congratulations! You saved the snowman!")
    else:
        print("Oh no! The snowman melted!")
        print("The secret word was:", secret_word)


def main():
    while True:
        play_game()

        replay = input("\nDo you want to play again? (y/n): ").lower().strip()

        if replay != "y":
            print("\nThanks for playing Snowman Meltdown!")
            break


if __name__ == "__main__":
    main()