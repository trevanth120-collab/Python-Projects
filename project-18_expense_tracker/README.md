# Project 18 – Expense Tracker 💰

A command-line Expense Tracker application developed using Python. This application helps users record daily expenses, organize spending by category, calculate total expenses, and view category-wise spending summaries.

## 🚀 Features

- **Add Expense:** Record expenses with a description, category, and amount.
- **View All Expenses:** Display all recorded transactions.
- **Calculate Total Expenses:** Automatically calculate total spending.
- **Category-wise Summary:** View spending grouped by expense category.
- **Input Validation:** Handle invalid amount entries.
- **Positive Amount Validation:** Prevent zero or negative expense values.
- **Interactive Menu:** Navigate through expense management options.

## 🛠️ Technologies Used

- Python 3
- Python Lists and Dictionaries
- Built-in Python Functions

No external libraries are required.

## ⚙️ How It Works

1. The application displays a menu with five options.
2. Users can add expenses by entering a description, category, and amount.
3. Each expense is stored as a dictionary inside a Python list.
4. Users can view all recorded expenses.
5. The application calculates total spending using Python's `sum()` function.
6. Category-wise spending is calculated using a dictionary.
7. The application continues running until the user selects Exit.

## ▶️ How to Run

**Prerequisite:** Python 3 must be installed.

Clone the repository:

```bash
git clone https://github.com/trevanth120-collab/Python-Projects.git
```

Navigate to the project directory:

```bash
cd Python-Projects/project-18_expense_tracker
```

Run the application:

```bash
python main.py
```

## 📸 Sample Output

```text
===== EXPENSE TRACKER =====

===== MAIN MENU =====
1. Add Expense
2. View All Expenses
3. View Total Expenses
4. Category-wise Summary
5. Exit

Enter your choice (1-5): 1

Enter expense description: Lunch
Enter category (Food/Travel/Shopping/Other): Food
Enter amount (₹): 150

Expense added successfully!

===== MAIN MENU =====
1. Add Expense
2. View All Expenses
3. View Total Expenses
4. Category-wise Summary
5. Exit

Enter your choice (1-5): 3

Total Expenses: ₹150.00

===== MAIN MENU =====
1. Add Expense
2. View All Expenses
3. View Total Expenses
4. Category-wise Summary
5. Exit

Enter your choice (1-5): 4

===== CATEGORY-WISE SUMMARY =====
Food: ₹150.00
```

## 🧠 Python Concepts Practiced

- Lists and dictionaries
- Nested data structures
- Functions and modular programming
- While loops and for loops
- Conditional statements
- Exception handling (`try-except`)
- Type conversion (`float()`)
- Built-in functions (`sum()`, `enumerate()`)
- Dictionary methods (`get()`)
- Basic financial calculations

## 📂 Project Structure

```text
project-18_expense_tracker/
│
├── main.py
├── README.md
└── screenshots/
    └── output.png
```

## 📷 Screenshot

![Expense Tracker Output](screenshots/output.png)

## ⚠️ Current Limitation

Expenses are stored in memory using a Python list. All recorded expenses are cleared when the application exits. File or database persistence is not included in this version.

## 🎯 Learning Outcomes

- Learned to manage expense records using Python data structures.
- Practised calculating totals and category-wise summaries.
- Improved input validation and exception handling.
- Applied Python programming concepts to a practical financial use case.
- Built a menu-driven command-line application.

---

**Author:** T Revanth

**GitHub:** [trevanth120-collab](https://github.com/trevanth120-collab)

**Repository:** [Python-Projects](https://github.com/trevanth120-collab/Python-Projects)