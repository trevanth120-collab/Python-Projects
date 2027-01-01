
print("===== CAESAR CIPHER =====")

def encrypt(text, shift):
    encrypted_text = ""

    for letter in text:
        if letter.isalpha():
            start = ord('A') if letter.isupper() else ord('a')

            shifted_letter = chr(
                (ord(letter) - start + shift) % 26 + start
            )

            encrypted_text += shifted_letter
        else:
            encrypted_text += letter

    return encrypted_text


def decrypt(text, shift):
    return encrypt(text, -shift)


while True:
    print("\n1. Encrypt a message")
    print("2. Decrypt a message")
    print("3. Exit")

    choice = input("\nEnter your choice (1/2/3): ")

    if choice == "1":
        message = input("Enter your message: ")

        try:
            shift = int(input("Enter shift number: "))

            result = encrypt(message, shift)
            print("Encrypted message:", result)

        except ValueError:
            print("Please enter a valid shift number.")

    elif choice == "2":
        message = input("Enter encrypted message: ")

        try:
            shift = int(input("Enter shift number: "))

            result = decrypt(message, shift)
            print("Decrypted message:", result)

        except ValueError:
            print("Please enter a valid shift number.")

    elif choice == "3":
        print("Thank you for using Caesar Cipher!")
        break

    else:
        print("Invalid choice! Please select 1, 2, or 3.")
