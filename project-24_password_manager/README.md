# Project 24 – Secure Password Manager

A Python-based Password Manager that securely stores website credentials using encryption.

## Features

- Create a password vault protected by a master password.
- Add website credentials.
- Retrieve saved credentials.
- Generate random 16-character passwords.
- Encrypt stored credentials using Fernet.
- Derive encryption keys using PBKDF2HMAC.
- Persist encrypted credentials locally.

## Technologies Used

- Python
- Cryptography
- Fernet Encryption
- PBKDF2HMAC
- JSON

## Project Structure

```text
project-24_password_manager/
│
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
└── screenshots/
    └── output.png
```

The `vault.json` file is created locally when the application runs. It is excluded from GitHub.

## Installation

Install the required dependency:

```bash
pip install -r requirements.txt
```

## Run the Project

```bash
python main.py
```

## Menu Options

1. Add Password
2. View Password
3. Generate Strong Password
4. Exit

## How It Works

1. The user creates a master password.
2. PBKDF2HMAC derives an encryption key using a randomly generated salt.
3. Fernet encrypts the credential data.
4. Encrypted credentials are stored in a local JSON file.
5. The master password is required to unlock and decrypt the vault.

## Python Concepts Practiced

- Functions
- Loops and conditional statements
- Exception handling
- File handling
- JSON serialization
- Random password generation
- Encryption and decryption
- Key derivation

## Security Notes

- The master password is not stored in the vault.
- Credentials are encrypted before being saved.
- Keep your master password safe because there is no recovery mechanism.
- Never upload `vault.json` to GitHub.
- This is an educational project and has not undergone a professional security audit.

## Author

T Revanth