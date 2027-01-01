# Project 12 – Password Strength Checker 🔐

## 📌 Overview

Password Strength Checker is a Python program that analyzes a password and determines its strength based on five security conditions.

It checks password length, uppercase letters, lowercase letters, numbers, and special characters.

## ✨ Features

- Checks whether the password contains at least 8 characters.
- Checks for uppercase letters.
- Checks for lowercase letters.
- Checks for numbers.
- Checks for special characters.
- Calculates a password strength score.
- Classifies passwords as Weak, Medium, or Strong.
- Displays suggestions to improve password strength.

## 🛠️ Technologies Used

- Python 3

## ⚙️ How It Works

1. The user enters a password.
2. The program checks its length.
3. It checks for uppercase and lowercase letters.
4. It checks for numbers and special characters.
5. Each satisfied condition adds one point.
6. The final score determines password strength.

### Password Strength Classification

| Score | Strength |
|---|---|
| 0–2 | Weak |
| 3–4 | Medium |
| 5 | Strong |

## 💻 Python Concepts Used

- Variables
- Conditional statements (`if`, `elif`, `else`)
- `for` loops and generator expressions
- `any()` function
- `len()` function
- String methods (`isupper()`, `islower()`, `isdigit()`, `isalnum()`)
- Boolean conditions
- Score-based logic

## ▶️ How to Run

1. Install Python 3.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run:

```bash
python main.py
```

5. Enter a password when prompted.

## 📷 Sample Output

**Strong Password**

```text
===== PASSWORD STRENGTH CHECKER =====
Enter your password: Hello@123

===== PASSWORD ANALYSIS =====
Password Strength: STRONG
Score: 5 / 5
```

**Medium