# Project 14 – Rock Paper Scissors Game ✊📄✂️

A command-line Rock Paper Scissors game built using Python. Play against the computer, which randomly selects its move in every round. The game determines the winner, tracks scores, and displays the final results.

## 🚀 Features

- Player vs Computer gameplay
- Random computer selection
- Interactive menu with four options
- Automatic winner detection
- Score tracking across multiple rounds
- Tie detection
- Input validation for invalid choices
- Option to quit the game
- Final score summary

## 🛠️ Technologies Used

- **Language:** Python 3
- **Module:** Random (Python Standard Library)
- **Interface:** Command Line Interface (CLI)

## 🎮 Game Rules

| Player Choice | Beats |
|---|---|
| Rock ✊ | Scissors |
| Paper 📄 | Rock |
| Scissors ✂️ | Paper |

- If both players choose the same option, the round is a tie.
- Otherwise, the winning choice earns one point.

## ⚙️ How the Game Works

1. The program displays the game menu.
2. The player selects Rock, Paper, or Scissors.
3. The computer randomly selects its move using `random.choice()`.
4. Both choices are displayed.
5. The program compares the choices and determines the winner.
6. The winner receives one point.
7. The scores are displayed after every round.
8. The player can continue playing or quit.
9. The final scores are displayed when the game ends.

## ▶️ How to Run

**1. Clone the repository**

```bash
git clone https://github.com/trevanth120-collab/Python-Projects.git
```

**2. Navigate to the project folder**

```bash
cd Python-Projects/project-14_rock_paper_scissors
```

**3. Run the program**

```bash
python main.py
```

## 💻 Sample Output

```text
===== ROCK PAPER SCISSORS =====

Choose your option:
1. Rock
2. Paper
3. Scissors
4. Quit

Enter your choice (1-4): 1

You chose: rock
Computer chose: scissors

You win this round!

----- SCORE -----
Player: 1
Computer: 0

===== FINAL SCORE =====
Player: 1
Computer: 0
Thanks for playing!
```

*Note: Computer selections and results vary because they are randomly generated.*

## 🧠 Python Concepts Practiced

- Variables and data types
- Lists
- While loops
- Conditional statements (`if`, `elif`, `else`)
- User input handling
- Random module
- Type conversion
- Logical operators
- Score tracking
- `break` and `continue`

## 📂 Project Structure

```text
project-14_rock_paper_scissors/
│
├── main.py
├── README.md
│
└── screenshots/
    └── output.png
```

## 📸 Output Screenshot

![Rock Paper Scissors Game Output](screenshots/output.png)

## 🎯 Learning Outcomes

Through this project, I practised implementing game logic, generating random computer choices, comparing user and computer inputs, maintaining scores, and handling invalid input using Python.

---

**Author:** T Revanth

**GitHub:** [@trevanth120-collab](https://github.com/trevanth120-collab)

**Repository:** [Python-Projects](https://github.com/trevanth120-collab/Python-Projects)