# Project 02 - Blackjack Game

## Description
A command-line Blackjack card game developed using Python. The player competes against the computer to get a score as close to 21 as possible without exceeding it.

## Features
- Random card generation
- Hit or Stand options
- Automatic Ace score adjustment (11 becomes 1 when necessary)
- Computer automatically draws cards until reaching 17
- Final winner determination
- Score calculation

## Technologies Used
- Python 3
- Random module

## Python Concepts Used
- Lists
- Functions
- While loops
- Conditional statements
- User input
- Random module

## How the Game Works
1. The player and computer receive two random cards.
2. The player's cards and score are displayed.
3. The computer displays its first card.
4. The player chooses `hit` to receive another card or `stand` to stop.
5. If the player's score exceeds 21, the player loses.
6. The computer draws cards until its score reaches at least 17.
7. Both scores are compared to determine the winner.

## Algorithm
1. Import the random module.
2. Create a list of available card values.
3. Generate random cards for the player and computer.
4. Calculate the total score using a function.
5. Adjust Ace from 11 to 1 if the score exceeds 21.
6. Accept the player's choice.
7. Generate additional cards when required.
8. Calculate the computer's score.
9. Compare scores and display the final result.

## How to Run

Make sure Python is installed.

```bash
python main.py
```

## Sample Output

```text
===== BLACKJACK GAME =====

Your cards: [3, 10, 1]
Your score: 14
Computer's first card: 10

===== FINAL RESULT =====
Your cards: [3, 10, 1]
Your score: 14
Computer cards: [10, 2, 6]
Computer score: 18
Computer wins!
```

## Project Structure

```text
project-02_blackjack_game/
│
├── main.py
├── README.md
└── screenshots/
    └── output.png
```

## Author
Revanth
