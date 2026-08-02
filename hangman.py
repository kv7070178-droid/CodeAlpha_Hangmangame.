import random

def choose_word():
    words = ["python", "hangman", "computer", "keyboard", "program"]
    return random.choice(words)

def display_progress(word, guessed_letters):
    display = ""
    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "
    return display.strip()

def play_hangman():
    word = choose_word()
    guessed_letters = []
    wrong_guesses = 0
    max_wrong_guesses = 6

    print("Welcome to Hangman!")
    print(f"The word has {len(word)} letters. You have {max_wrong_guesses} incorrect guesses allowed.")

    while wrong_guesses < max_wrong_guesses:
        print("\n" + display_progress(word, guessed_letters))
        print(f"Wrong guesses: {wrong_guesses}/{max_wrong_guesses}")

        guess = input("Guess a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter. Try again.")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print(f"Good guess! '{guess}' is in the word.")
            if all(letter in guessed_letters for letter in word):
                print("\n" + display_progress(word, guessed_letters))
                print(f"Congratulations! You guessed the word: {word}")
                return
        else:
            wrong_guesses += 1
            print(f"Sorry, '{guess}' is not in the word.")

    print("\nGame over! You ran out of guesses.")
    print(f"The word was: {word}")

def main():
    play_again = "yes"
    while play_again == "yes":
        play_hangman()
        play_again = input("\nDo you want to play again? (yes/no): ").lower()

    print("Thanks for playing Hangman!")

if __name__ == "__main__":
    main()
