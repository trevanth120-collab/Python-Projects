
import random

accounts = [
    {"name": "Instagram", "followers": 700, "description": "Social media platform"},
    {"name": "Cristiano Ronaldo", "followers": 650, "description": "Footballer"},
    {"name": "Lionel Messi", "followers": 500, "description": "Footballer"},
    {"name": "Taylor Swift", "followers": 280, "description": "Musician"},
    {"name": "Virat Kohli", "followers": 270, "description": "Cricketer"},
    {"name": "NASA", "followers": 100, "description": "Space agency"},
    {"name": "MrBeast", "followers": 110, "description": "YouTuber"},
    {"name": "National Geographic", "followers": 290, "description": "Magazine"},
    {"name": "Beyonce", "followers": 310, "description": "Musician"},
    {"name": "Netflix", "followers": 45, "description": "Entertainment platform"}
]


def display_account(account, label):
    print(f"{label}: {account['name']}, "
          f"a {account['description']}")


def play_game():
    score = 0
    game_over = False

    account_b = random.choice(accounts)

    print("\n===== HIGHER OR LOWER GAME =====")

    while not game_over:
        account_a = account_b

        account_b = random.choice(accounts)

        while account_a == account_b:
            account_b = random.choice(accounts)

        print("\n--------------------------------")

        display_account(account_a, "Compare A")
        print(f"Followers: {account_a['followers']} million")

        print("\nVS\n")

        display_account(account_b, "Compare B")

        choice = input(
            "\nWho has more followers? Type A or B: "
        ).upper()

        if choice not in ["A", "B"]:
            print("Invalid choice! Please enter A or B.")
            account_b = account_a
            continue

        if account_a["followers"] > account_b["followers"]:
            correct_answer = "A"
        else:
            correct_answer = "B"

        if choice == correct_answer:
            score += 1
            print("\nCorrect answer!")
            print(f"Your current score: {score}")
        else:
            print("\nWrong answer!")
            print(f"Final score: {score}")
            game_over = True

    print("\n===== GAME OVER =====")


play_game()
