"""A number guessing game and a file-based word counter."""

import random


def play_guessing_game():
    secret_number = random.randint(1, 100)
    attempts = 0
    print("I'm thinking of a number from 1 to 100.")

    while True:
        guess_text = input("Your guess: ").strip()
        try:
            guess = int(guess_text)
        except ValueError:
            print("Enter a whole number from 1 to 100.")
            continue

        if not 1 <= guess <= 100:
            print("Your guess must be between 1 and 100.")
            continue

        attempts += 1
        if guess < secret_number:
            print("Too low!")
        elif guess > secret_number:
            print("Too high!")
        else:
            print(f"Correct! You guessed it in {attempts} attempts.")
            break


def count_words_in_file(file_path):
    """Return the number of whitespace-separated words in a UTF-8 text file."""
    with open(file_path, "r", encoding="utf-8") as text_file:
        return len(text_file.read().split())


def run_word_counter():
    while True:
        file_path = input("Path to a text file: ").strip().strip('"')
        try:
            word_count = count_words_in_file(file_path)
        except FileNotFoundError:
            print("That file was not found. Check the path and try again.")
        except IsADirectoryError:
            print("That path is a folder. Enter a text file path.")
        except UnicodeDecodeError:
            print("That file could not be read as UTF-8 text.")
        else:
            print(f"Word count: {word_count}")
            break


def main():
    while True:
        print("\nNumber Guessing Game & Word Counter")
        print("1. Play the guessing game")
        print("2. Count words in a text file")
        print("3. Quit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            play_guessing_game()
        elif choice == "2":
            run_word_counter()
        elif choice == "3":
            break
        else:
            print("Please choose 1, 2, or 3.")


if __name__ == "__main__":
    main()
