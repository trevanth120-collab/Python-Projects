# Project 17 – Contact Book 📒

A command-line Contact Book application developed using Python. It allows users to manage contact information through a simple menu-driven interface, including adding, viewing, searching, updating, and deleting contacts.

## 🚀 Features

- **Add Contact:** Save a new contact with name, phone number, and email address.
- **View Contacts:** Display all saved contacts.
- **Search Contact:** Find a contact using their name.
- **Update Contact:** Modify an existing contact's phone number or email address.
- **Delete Contact:** Remove a contact from the contact book.
- **Duplicate Prevention:** Prevent adding contacts with an existing name.
- **Input Validation:** Handle empty names and invalid menu choices.
- **Interactive Menu:** Navigate through contact management operations.

## 🛠️ Technologies Used

- Python 3
- Python Dictionaries
- Built-in Python Functions

No external libraries are required.

## ⚙️ How It Works

1. The application displays a menu containing six options.
2. Users can add contacts by entering their name, phone number, and email address.
3. Contact information is stored in a Python dictionary.
4. Users can view all saved contact details.
5. The search feature finds contacts using their names.
6. The update feature allows users to change phone numbers or email addresses.
7. The delete feature removes selected contacts.
8. The application continues running until the user selects Exit.

## ▶️ How to Run

**Prerequisite:** Python 3 must be installed.

Clone the repository:

```bash
git clone https://github.com/trevanth120-collab/Python-Projects.git
```

Navigate to the project directory:

```bash
cd Python-Projects/project-17_contact_book
```

Run the application:

```bash
python main.py
```

## 📸 Sample Output

```text
===== CONTACT BOOK =====

===== MAIN MENU =====
1. Add Contact
2. View Contacts
3. Search Contact
4. Update Contact
5. Delete Contact
6. Exit

Enter your choice (1-6): 1

Enter contact name: Revanth
Enter phone number: 9876543210
Enter email address: revanth@gmail.com

Contact added successfully!

===== MAIN MENU =====
1. Add Contact
2. View Contacts
3. Search Contact
4. Update Contact
5. Delete Contact
6. Exit

Enter your choice (1-6): 2

===== SAVED CONTACTS =====

Name: Revanth
Phone: 9876543210
Email: revanth@gmail.com
```

## 🧠 Python Concepts Practiced

- Dictionaries and nested dictionaries
- Key-value pairs
- Dictionary methods and operations
- Functions and modular programming
- While loops and for loops
- Conditional statements
- User input handling
- CRUD operations (Create, Read, Update, Delete)
- Basic input validation

## 📂 Project Structure

```text
project-17_contact_book/
│
├── main.py
├── README.md
└── screenshots/
    └── output.png
```

## 📷 Screenshot

![Contact Book Output](screenshots/output.png)

## ⚠️ Current Limitation

Contact information is stored in memory using a Python dictionary. Therefore, all contacts are cleared when the application exits. Persistent file or database storage is not included in this version.

## 🎯 Learning Outcomes

- Learned to manage structured information using dictionaries.
- Implemented CRUD operations in a real-world application.
- Practised organizing code using functions.
- Improved problem-solving and input-validation skills.
- Built a menu-driven Python application.

---

**Author:** T Revanth

**GitHub:** [trevanth120-collab](https://github.com/trevanth120-collab)

**Repository:** [Python-Projects](https://github.com/trevanth120-collab/Python-Projects)