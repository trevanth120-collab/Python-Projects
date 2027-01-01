
import secrets
import string

print("===== PASSWORD GENERATOR =====")

while True:
    try:
        length = int(input("Enter password length (minimum 8): "))

        if length < 8:
            print("Password length must be at least 8.")
        else:
            break

    except ValueError:
        print("Please enter a valid number.")

characters = string.ascii_letters + string.digits + string.punctuation

password = ''.join(secrets.choice(characters) for _ in range(length))

print("\nYour generated password is:")
print(password)
print("\nPassword generated successfully!")
