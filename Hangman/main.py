# Use match and cases in place of elif code.
# Write out all functions first. Divide functino to do tiny individual things.
# If you have a bunch of similarly named variable, e.g. slot1, slot2, slot2, try to use a list.
# Use continue to move past the iteration if the user inputs something invalid.

def draw_hangman(guesses):
    hangman_art = {
0:("  +-----+",
   "  |     |",
   "        |",
   "        |",
   "        |",
   "        |",
   "==========="),

1:("  +-----+",
   "  |     |",
   "  o     |",
   "        |",
   "        |",
   "        |",
   "==========="),

2:("  +-----+",
   "  |     |",
   "  o     |",
   "  |     |",
   "        |",
   "        |",
   "==========="),

3:("  +-----+",
   "  |     |",
   "  o     |",
   "  |\\    |",
        "        |",
    "        |",
    "==========="),

4:("  +-----+",
   "  |     |",
   "  o     |",
   " /|\\    |",
   "        |",
   "        |",
   "==========="),

5:("  +-----+",
   "  |     |",
   "  o     |",
   " /|\\    |",
   "   \\    |",
   "        |",
   "==========="),
6:("  +-----+",
   "  |     |",
   "  o     |",
   " /|\\    |",
   " / \\    |",
   "        |",
   "==========="),
7:("  +-----+",
   "  |     |",
   "  o     |",
   " /|\\    |",
   " /|\\    |",
   "        |",
   "==========="),}

    for line in hangman_art[guesses]:
        print(line)


def startup():
    secret_word = " "
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print("~ Welcome to Python hangman! ~")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

    secret_word = input("Type in the secret word: ")

    for i in range(30):
        print()

    secret_word = secret_word.lower()
    return secret_word


def guess_letter(secret_word, guesses, word_progress, guessed_letters):
    guess = ""

    for char in word_progress:
        print(f" {char} ", end="")
    print()

    if not len(guessed_letters) == 0:
        print(f"Already guessed letters: ", end="")
        for letter in guessed_letters:
            print(letter, end=" ")
        print()

    while not guess.isalpha() or not len(guess) == 1 or guess in guessed_letters:
        guess = input("Guess a letter: ").lower()

    if not guess in secret_word:
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print(f"'{guess.upper()}' is not in the secret word.")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        guesses += 1
    else:
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print(f"'{guess.upper()}' is in the secret word.")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~")

    guessed_letters.append(guess)
    for x in range(0,len(secret_word)):
        if secret_word[x] == guess:
            word_progress[x] = guess

    guessed_letters = guessed_letters.sort()
    return guesses, word_progress


def main():
    secret_word = startup()
    guessed_letters = []
    word_progress = []
    guesses = 0
    for letter in secret_word:
        if letter == " ":
            word_progress.append(" ")
        else:
            word_progress.append("_")
    # Gameplay loop
    while True:
        guesses, word_progress = guess_letter(secret_word, guesses, word_progress, guessed_letters)
        draw_hangman(guesses)

        if guesses >= 7:
            print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~" + "~" * len(secret_word))
            print(f"~ You lose! The secret word was {secret_word} ~")
            print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~" + "~" * len(secret_word))
            break
        elif not "_" in word_progress:
            print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~" + "~" * len(secret_word))
            print(f"~ You won! The secret word was {secret_word} ~")
            print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~" + "~" * len(secret_word))
            break

if __name__ == "__main__":
    main()