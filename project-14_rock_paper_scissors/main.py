
import random

print("===== ROCK PAPER SCISSORS =====")

choices = ["rock", "paper", "scissors"]

player_score = 0
computer_score = 0

while True:
    print("\nChoose your option:")
    print("1. Rock")
    print("2. Paper")
    print("3. Scissors")
    print("4. Quit")

    choice = input("Enter your choice (1-4): ")

    if choice == "4":
        break

    if choice not in ["1", "2", "3"]:
        print("Invalid choice! Try again.")
        continue

    player_choice = choices[int(choice) - 1]
    computer_choice = random.choice(choices)

    print("\nYou chose:", player_choice)
    print("Computer chose:", computer_choice)

    if player_choice == computer_choice:
        print("It's a tie!")

    elif (
        (player_choice == "rock" and computer_choice == "scissors")
        or (player_choice == "paper" and computer_choice == "rock")
        or (player_choice == "scissors" and computer_choice == "paper")
    ):
        print("You win this round!")
        player_score += 1

    else:
        print("Computer wins this round!")
        computer_score += 1

    print("\n----- SCORE -----")
    print("Player:", player_score)
    print("Computer:", computer_score)

print("\n===== FINAL SCORE =====")
print("Player:", player_score)
print("Computer:", computer_score)
print("Thanks for playing!")
