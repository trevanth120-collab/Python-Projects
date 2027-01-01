# Project 04 - Coffee Machine Simulator

## Description
A command-line Coffee Machine Simulator developed using Python. Users can select coffee drinks, insert virtual coins, and receive their coffee if sufficient payment and ingredients are available.

## Features
- Three coffee options: Espresso, Latte and Cappuccino
- Ingredient availability checking
- Virtual coin payment system
- Automatic change calculation
- Refund when payment is insufficient
- Automatic ingredient deduction
- Machine resource report
- Machine shutdown option

## Technologies Used
- Python 3

## Python Concepts Used
- Dictionaries
- Functions
- While loops
- For loops
- Conditional statements
- User input
- Arithmetic operations

## How the Machine Works
1. The user selects a coffee.
2. The machine checks ingredient availability.
3. The machine displays the coffee price.
4. The user inserts virtual coins.
5. The machine calculates the total payment.
6. If payment is insufficient, the money is refunded.
7. If payment is sufficient, change is calculated.
8. Coffee is prepared and ingredients are deducted.
9. The user can check the machine report or turn it off.

## Algorithm
1. Create a menu containing coffee ingredients and prices.
2. Initialize available resources.
3. Display the coffee selection options.
4. Check whether sufficient resources are available.
5. Collect coins and calculate payment.
6. Compare payment with the coffee price.
7. Refund insufficient payments.
8. Calculate change for successful payments.
9. Deduct ingredients and update machine earnings.
10. Display the machine report when requested.

## How to Run

```bash
python main.py
```

## Sample Output

```text
===== COFFEE MACHINE =====

Your espresso costs Rs. 50.

Please insert coins.

Here is your espresso. Enjoy!

===== MACHINE REPORT =====
Water: 950 ml
Milk: 500 ml
Coffee: 182 g
Money: Rs. 50
```

## Project Structure

```text
project-04_coffee_machine/
│
├── main.py
├── README.md
└── screenshots/
    └── output.png
```

## Author
T Revanth