# Project 13 – Tic Tac Toe Game ❌⭕

## 📌 Overview

Tic Tac Toe is a two-player Python game played on a 3×3 grid. Players take turns placing X and O on the board. The first player to complete a row, column, or diagonal wins.

## ✨ Features

- Two-player gameplay (X and O).
- Interactive 3×3 game board.
- Automatic player switching.
- Detects all eight winning combinations.
- Detects draw situations.
- Prevents selecting occupied positions.
- Validates user input.
- Option to play again.

## 🛠️ Technologies Used

- Python 3

## ⚙️ How It Works

1. The game creates an empty 3×3 board.
2. Player X starts the game.
3. The player selects a position from 1 to 9.
4. The program places the player's symbol.
5. The program checks all eight winning combinations.
6. If no player wins, the turn switches.
7. If the board fills without a winner, the game ends in a draw.
8. Players can choose to play again.

## 🏆 Winning Combinations

- Three horizontal rows.
- Three vertical columns.
- Two diagonals.

## 💻 Python Concepts Used

- Lists
- Functions
- While loops
- Conditional statements
- Exception handling
- List slicing
- List comprehensions
- `all()` function
- `continue` and `break`
- User input handling

## ▶️ How to Run

1. Install Python 3.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run:

```bash
python main.py
```

5. Follow the instructions to play.

## 📷 Sample Output

```text
===== TIC TAC TOE =====

 X | X | X
---+---+---
 O | O |  
---+---+---
   |   | O

Congratulations! Player X wins!

Play again? (yes/no):
```

## 📂 Project Structure

```text
project-13_tic_tac_toe/
│
├── main.py
├── README.md
│
└── screenshots/
    └── output.png
```

## 🎯 Learning Outcome

Through this project, I learned how to work with lists, create reusable functions, manage player turns, validate user input, and implement winning and draw conditions.

## 👨‍💻 Author

**T Revanth**