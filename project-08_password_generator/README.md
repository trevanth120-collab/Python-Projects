# Project 08 – Password Generator 🔐

## Overview
A Python-based Password Generator that creates unpredictable passwords using uppercase letters, lowercase letters, numbers, and special characters.

## Features
- Generates random passwords.
- Supports uppercase and lowercase letters.
- Includes numbers and special characters.
- Allows users to choose password length.
- Minimum password length of 8 characters.
- Handles invalid input using exception handling.

## Technologies Used
- Python 3
- secrets module
- string module

## How It Works
1. The program asks the user to enter a password length.
2. It validates that the input is a number.
3. It checks that the password length is at least 8.
4. It combines letters, digits, and special characters.
5. The `secrets` module randomly selects characters.
6. The generated password is displayed.

## Concepts Practiced
- Python loops
- Conditional statements
- Exception handling (`try-except`)
- String manipulation
- Python modules
- List/string generation using `join()`

## How to Run

```bash
python main.py
```

## Sample Output

```text
===== PASSWORD GENERATOR =====
Enter password length (minimum 8): 12

Your generated password is:
Example@1234X

Password generated successfully!
```

*Note: The sample password is illustrative. Actual output changes each time.*

## Project Structure

```text
project-08_password_generator/
│
├── main.py
├── README.md
└── screenshots/
    └── output.png
```

## Learning Outcome
Learned how to generate unpredictable passwords using Python's `secrets` module and validate user input.

## Author
T Revanth