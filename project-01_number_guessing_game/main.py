import random

print("=" * 40)
print("       NUMBER GUESSING GAME")
print("=" * 40)

secret_number = random.randint(1, 100)
attempts = 0

while True:
    guess = int(input("\nGuess a number (1-100): "))
    attempts += 1

    if guess < secret_number:
        print("Too low! Try higher.")
    elif guess > secret_number:
        print("Too high! Try lower.")
    else:
        print(f"\nCongratulations! You won!")
        print(f"Secret number: {secret_number}")
        print(f"Attempts taken: {attempts}")
        break