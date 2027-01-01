print("===== EXPENSE TRACKER =====")

expenses = []


def add_expense():
    description = input("Enter expense description: ").strip()
    category = input("Enter category (Food/Travel/Shopping/Other): ").strip()

    try:
        amount = float(input("Enter amount (₹): "))

        if amount <= 0:
            print("Amount must be greater than zero!")
            return

        expenses.append({
            "description": description,
            "category": category,
            "amount": amount
        })

        print("Expense added successfully!")

    except ValueError:
        print("Please enter a valid amount!")


def view_expenses():
    if not expenses:
        print("No expenses recorded.")
        return

    print("\n===== ALL EXPENSES =====")

    for index, expense in enumerate(expenses, start=1):
        print(f"\n{index}. {expense['description']}")
        print(f"Category: {expense['category']}")
        print(f"Amount: ₹{expense['amount']:.2f}")


def total_expenses():
    total = sum(expense["amount"] for expense in expenses)

    print(f"\nTotal Expenses: ₹{total:.2f}")


def category_summary():
    if not expenses:
        print("No expenses available.")
        return

    summary = {}

    for expense in expenses:
        category = expense["category"]
        summary[category] = summary.get(category, 0) + expense["amount"]

    print("\n===== CATEGORY-WISE SUMMARY =====")

    for category, amount in summary.items():
        print(f"{category}: ₹{amount:.2f}")


while True:
    print("\n===== MAIN MENU =====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Expenses")
    print("4. Category-wise Summary")
    print("5. Exit")

    choice = input("\nEnter your choice (1-5): ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        total_expenses()
    elif choice == "4":
        category_summary()
    elif choice == "5":
        print("Thank you for using Expense Tracker!")
        break
    else:
        print("Invalid choice! Please select 1-5.")