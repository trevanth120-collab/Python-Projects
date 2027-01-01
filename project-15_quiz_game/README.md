# Project 15 – Python Quiz Game 🧠

An interactive command-line quiz application developed using Python. The game presents multiple-choice questions, validates user answers, calculates scores, and provides performance feedback based on the final percentage.

## 🚀 Features

- Interactive multiple-choice quiz
- Five predefined Python questions
- Four options for every question
- Automatic answer validation
- Case-insensitive answer input
- Invalid input handling
- Real-time correct and incorrect feedback
- Automatic score calculation
- Percentage-based performance evaluation
- Replay option to attempt the quiz again

## 🛠️ Technologies Used

- **Language:** Python 3
- **Interface:** Command Line Interface (CLI)
- **Modules:** No external libraries required

## 🎮 How the Quiz Works

1. The program displays a question with four options.
2. The player selects an answer (A, B, C, or D).
3. The program validates the input.
4. The selected answer is compared with the correct answer.
5. The score increases for every correct answer.
6. After all questions, the final score and percentage are calculated.
7. Performance feedback is displayed based on the score.
8. The player can choose to play again.

## 📊 Scoring System

| Percentage | Feedback |
|---|---|
| 80% – 100% | Excellent performance! |
| 50% – 79% | Good effort! |
| Below 50% | Keep practising! |

## ▶️ How to Run

**1. Clone the repository**

```bash
git clone https://github.com/trevanth120-collab/Python-Projects.git
```

**2. Navigate to the project directory**

```bash
cd Python-Projects/project-15_quiz_game
```

**3. Execute the program**

```bash
python main.py
```

## 💻 Sample Output

```text
===== PYTHON QUIZ GAME =====

1. Which language is used for Python development?
A. HTML
B. Python
C. CSS
D. SQL

Enter your answer (A/B/C/D): B
Correct answer!

===== QUIZ RESULTS =====
Your score: 5 / 5
Percentage: 100.0 %
Excellent performance!

Do you want to play again? (yes/no): no
Thanks for playing!
```

*Note: This is an illustrative sample output. Actual results depend on the answers entered.*

## 🧠 Python Concepts Practiced

- Variables and data types
- Lists and dictionaries
- Functions
- `for` and `while` loops
- Conditional statements
- User input handling
- String methods (`upper()` and `lower()`)
- Dictionary access
- Score calculation
- Percentage calculation
- Input validation

## 📂 Project Structure

```text
project-15_quiz_game/
│
├── main.py
├── README.md
│
└── screenshots/
    └── output.png
```

## 📸 Output Screenshot

![Python Quiz Game Output](screenshots/output.png)

## 🎯 Learning Outcomes

This project helped me practise organizing questions using Python dictionaries, iterating through collections, validating user input, implementing scoring logic, and building an interactive command-line application.

---

**Author:** T Revanth

**GitHub:** [@trevanth120-collab](https://github.com/trevanth120-collab)

**Repository:** [Python-Projects](https://github.com/trevanth120-collab/Python-Projects)