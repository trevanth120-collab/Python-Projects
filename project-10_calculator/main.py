
print("===== PYTHON CALCULATOR =====")

def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    if n2 == 0:
        return "Error! Division by zero is not allowed."
    return n1 / n2


operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide
}

while True:
    try:
        num1 = float(input("\nEnter first number: "))
        num2 = float(input("Enter second number: "))

        print("\nSelect an operation:")
        for symbol in operations:
            print(symbol)

        operation = input("Enter operation (+, -, *, /): ")

        if operation not in operations:
            print("Invalid operation!")
        else:
            calculation = operations[operation]
            result = calculation(num1, num2)
            print(f"\nResult: {result}")

    except ValueError:
        print("Please enter valid numbers.")

    again = input("\nDo you want to calculate again? (yes/no): ").lower()

    if again != "yes":
        print("\nThank you for using the calculator!")
        break
