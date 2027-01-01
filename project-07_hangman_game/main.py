
import random

# List of words
word_list = [
    "python",
    "computer",
    "developer",
    "programming",
    "database",
    "keyboard",
    "internet",
    "software"
]

# Select a random word
chosen_word = random.choice(word_list)

# Game variables
guessed_letters = []
lives = 6
display = ["_"] * len(chosen_word)

print("=" * 40)
print("          HANGMAN GAME")
print("=" * 40)

# Main game loop
while lives > 0 and "_" in display:

    print("\nWord:", " ".join(display))
    print("Lives remaining:", lives)

    guess = input("Guess a letter: ").lower().strip()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single alphabet letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    # Check the guessed letter
    if guess in chosen_word:
        print("Correct guess!")

        for index in range(len(chosen_word)):
            if chosen_word[index] == guess:
                display[index] = guess

    else:
        print("Wrong guess!")
        lives -= 1

# Final result
print("\n" + "=" * 40)

if "_" not in display:
    print("CONGRATULATIONS! YOU WON!")
else:
    print("GAME OVER! YOU LOST.")

print("The word was:", chosen_word.upper())
print("Letters guessed:", ", ".join(guessed_letters))
print("=" * 40)
