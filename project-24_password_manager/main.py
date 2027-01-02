
import os
import json
import base64
import secrets
import string
import getpass

from cryptography.fernet import Fernet, InvalidToken
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC


VAULT_FILE = "vault.json"


def derive_key(master_password, salt):
    """Derive an encryption key from the master password."""
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=600000
    )

    key = base64.urlsafe_b64encode(
        kdf.derive(master_password.encode())
    )

    return Fernet(key)


def create_vault():
    print("\n===== CREATE PASSWORD VAULT =====")

    while True:
        master_password = getpass.getpass("Create master password: ")

        if len(master_password) < 12:
            print("Master password must contain at least 12 characters.")
            continue

        confirm_password = getpass.getpass("Confirm master password: ")

        if master_password != confirm_password:
            print("Passwords do not match. Try again.")
            continue

        break

    salt = os.urandom(16)
    encryption = derive_key(master_password, salt)

    credentials = {}

    encrypted_data = encryption.encrypt(
        json.dumps(credentials).encode()
    )

    vault_data = {
        "salt": base64.b64encode(salt).decode(),
        "data": encrypted_data.decode()
    }

    with open(VAULT_FILE, "w") as file:
        json.dump(vault_data, file)

    print("\nPassword vault created successfully!")

    return encryption, credentials


def unlock_vault():
    if not os.path.exists(VAULT_FILE):
        return create_vault()

    print("\n===== UNLOCK PASSWORD VAULT =====")

    with open(VAULT_FILE, "r") as file:
        vault_data = json.load(file)

    salt = base64.b64decode(vault_data["salt"])
    encrypted_data = vault_data["data"].encode()

    master_password = getpass.getpass("Enter master password: ")

    encryption = derive_key(master_password, salt)

    try:
        decrypted_data = encryption.decrypt(encrypted_data)
        credentials = json.loads(decrypted_data.decode())

        print("\nVault unlocked successfully!")
        return encryption, credentials

    except InvalidToken:
        print("\nIncorrect master password or corrupted vault.")
        return None, None


def save_vault(encryption, credentials):
    encrypted_data = encryption.encrypt(
        json.dumps(credentials).encode()
    )

    with open(VAULT_FILE, "r") as file:
        vault_data = json.load(file)

    vault_data["data"] = encrypted_data.decode()

    with open(VAULT_FILE, "w") as file:
        json.dump(vault_data, file)


def add_password(encryption, credentials):
    website = input("Enter website: ").strip()
    username = input("Enter username/email: ").strip()
    password = getpass.getpass("Enter password: ")

    if not website or not username or not password:
        print("All fields are required.")
        return

    credentials[website] = {
        "username": username,
        "password": password
    }

    save_vault(encryption, credentials)
    print("Credential saved securely!")


def view_password(credentials):
    website = input("Enter website to search: ").strip()

    if website in credentials:
        print("\nWebsite:", website)
        print("Username:", credentials[website]["username"])
        print("Password:", credentials[website]["password"])
    else:
        print("No credentials found for this website.")


def generate_password():
    characters = string.ascii_letters + string.digits + string.punctuation

    password = "".join(
        secrets.choice(characters) for _ in range(16)
    )

    print("\nGenerated password:", password)


def main():
    encryption, credentials = unlock_vault()

    if encryption is None:
        return

    while True:
        print("\n===== PASSWORD MANAGER =====")
        print("1. Add Password")
        print("2. View Password")
        print("3. Generate Strong Password")
        print("4. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_password(encryption, credentials)

        elif choice == "2":
            view_password(credentials)

        elif choice == "3":
            generate_password()

        elif choice == "4":
            print("Password Manager closed.")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
