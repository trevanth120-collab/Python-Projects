# Project 11 – Caesar Cipher 🔐

## Overview
A Python-based Caesar Cipher program that encrypts and decrypts messages by shifting alphabetic characters by a user-defined number of positions.

## Features
- Encrypts messages using a shift number.
- Decrypts encrypted messages.
- Supports uppercase and lowercase letters.
- Preserves spaces, numbers and special characters.
- Handles invalid shift inputs.
- Provides a simple menu-driven interface.

## Technologies Used
- Python 3

## How It Works
1. The user selects encryption or decryption.
2. The program asks for a message and shift number.
3. Each alphabetic character is converted into its Unicode value using `ord()`.
4. The shift is applied using modular arithmetic (`% 26`).
5. The `chr()` function converts the result back into a character.
6. For decryption, the program applies the negative shift.
7. The transformed message is displayed.

## Concepts Practiced
- Python functions
- String manipulation
- For loops
- While loops
- Conditional statements
- ASCII/Unicode character conversion
- Modular arithmetic
- Exception handling

## How to Run

```bash
python main.py
```

## Sample Output

```text
===== CAESAR CIPHER =====

1. Encrypt a message
2. Decrypt a message
3. Exit

Enter your choice (1/2/3): 1
Enter your message: HELLO
Enter shift number: 3
Encrypted message: KHOOR

1. Encrypt a message
2. Decrypt a message
3. Exit

Enter your choice (1/2/3): 2
Enter encrypted message: KHOOR
Enter shift number: 3
Decrypted message: HELLO
```

## Project Structure

```text
project-11_caesar_cipher/
│
├── main.py
├── README.md
└── screenshots/
    └── output.png
```

## Learning Outcome
Learned how to implement basic encryption and decryption using string manipulation, character conversion and modular arithmetic in Python.

**Note:** Caesar Cipher is an educational encryption technique and should not be used to protect sensitive information.

## Author
T Revanth