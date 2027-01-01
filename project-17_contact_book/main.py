print("===== CONTACT BOOK =====")

contacts = {}


def add_contact():
    name = input("Enter contact name: ").strip()

    if not name:
        print("Name cannot be empty!")
        return

    if name in contacts:
        print("Contact already exists!")
        return

    phone = input("Enter phone number: ").strip()
    email = input("Enter email address: ").strip()

    contacts[name] = {
        "phone": phone,
        "email": email
    }

    print("Contact added successfully!")


def view_contacts():
    if not contacts:
        print("No contacts available.")
        return

    print("\n===== SAVED CONTACTS =====")

    for name, details in contacts.items():
        print(f"\nName: {name}")
        print(f"Phone: {details['phone']}")
        print(f"Email: {details['email']}")


def search_contact():
    name = input("Enter name to search: ").strip()

    if name in contacts:
        print("\nContact found!")
        print("Name:", name)
        print("Phone:", contacts[name]["phone"])
        print("Email:", contacts[name]["email"])
    else:
        print("Contact not found!")


def update_contact():
    name = input("Enter name to update: ").strip()

    if name not in contacts:
        print("Contact not found!")
        return

    print("1. Update phone number")
    print("2. Update email address")

    choice = input("Enter your choice: ")

    if choice == "1":
        contacts[name]["phone"] = input("Enter new phone number: ").strip()
        print("Phone number updated successfully!")

    elif choice == "2":
        contacts[name]["email"] = input("Enter new email address: ").strip()
        print("Email updated successfully!")

    else:
        print("Invalid choice!")


def delete_contact():
    name = input("Enter name to delete: ").strip()

    if name in contacts:
        del contacts[name]
        print("Contact deleted successfully!")
    else:
        print("Contact not found!")


while True:
    print("\n===== MAIN MENU =====")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

    choice = input("\nEnter your choice (1-6): ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        view_contacts()
    elif choice == "3":
        search_contact()
    elif choice == "4":
        update_contact()
    elif choice == "5":
        delete_contact()
    elif choice == "6":
        print("Thank you for using Contact Book!")
        break
    else:
        print("Invalid choice! Please select 1-6.")