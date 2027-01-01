# Project 03 - Higher or Lower Game

## Description
Higher or Lower is a Python command-line guessing game where the player compares two accounts and guesses which account has more followers.

## Features
- Random account selection
- Account comparison
- A/B guessing system
- Score tracking
- Automatic answer checking
- Game-over system

## Technologies Used
- Python 3
- Random module

## Python Concepts Used
- Lists
- Dictionaries
- Functions
- While loops
- Conditional statements
- User input
- Random selection

## How the Game Works
1. Two random accounts are selected.
2. The follower count of Account A is displayed.
3. The follower count of Account B is hidden.
4. The player guesses which account has more followers.
5. If the answer is correct, the score increases.
6. If the answer is incorrect, the game ends.
7. The final score is displayed.

## Algorithm
1. Import the random module.
2. Create a list of accounts with names, follower counts and descriptions.
3. Select two different accounts randomly.
4. Display Account A's follower count.
5. Ask the player to choose A or B.
6. Compare the follower counts.
7. Increase the score for a correct answer.
8. End the game when the player answers incorrectly.
9. Display the final score.

## How to Run

```bash
python main.py
```

## Sample Output

```text
===== HIGHER OR LOWER GAME =====

Compare A: MrBeast, a YouTuber
Followers: 110 million

VS

Compare B: Netflix, an Entertainment platform

Who has more followers? Type A or B: A

Correct answer!
Your current score: 1

===== GAME OVER =====
Final score: 12
```

## Project Structure

```text
project-03_higher_lower_game/
│
├── main.py
├── README.md
└── screenshots/
    └── output.png
```

## Author
T Revanth
