# Project 09 – Blind Auction Program 🔨

## Overview
A Python-based Blind Auction Program where multiple bidders can secretly enter their bids. The program identifies and announces the highest bidder.

## Features
- Accepts multiple bidders.
- Stores bidder names and bid amounts.
- Finds the highest bidder automatically.
- Validates bidder names.
- Rejects invalid and negative bid amounts.
- Handles invalid input using exception handling.
- Clears the terminal between bidders.

## Technologies Used
- Python 3
- `os` module

## How It Works
1. The program asks the first bidder to enter their name.
2. The bidder enters their bid amount.
3. The bid is stored in a Python dictionary.
4. The program asks whether another bidder wants to participate.
5. The process repeats for additional bidders.
6. When bidding ends, a function compares all bids.
7. The highest bidder and winning amount are displayed.

## Concepts Practiced
- Python dictionaries
- Functions
- For loops
- While loops
- Conditional statements
- Exception handling
- String methods
- Python modules

## How to Run

```bash
python main.py
```

## Sample Output

```text
===== BLIND AUCTION PROGRAM =====

Enter your name: Revanth
Enter your bid amount (₹): 500

Are there any other bidders? no

===== AUCTION RESULTS =====
Winner: Revanth
Winning bid: ₹500
```

## Project Structure

```text
project-09_blind_auction/
│
├── main.py
├── README.md
└── screenshots/
    └── output.png
```

## Learning Outcome
Learned how to store multiple bidders using dictionaries, compare bid values, and identify the highest bidder using Python functions and loops.

## Author
T Revanth