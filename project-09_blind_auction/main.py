
import os

print("===== BLIND AUCTION PROGRAM =====")

bids = {}

def find_highest_bidder(bidding_record):
    highest_bid = 0
    winner = ""

    for bidder in bidding_record:
        bid_amount = bidding_record[bidder]

        if bid_amount > highest_bid:
            highest_bid = bid_amount
            winner = bidder

    print("\n===== AUCTION RESULTS =====")
    print(f"Winner: {winner}")
    print(f"Winning bid: ₹{highest_bid}")


while True:
    name = input("\nEnter your name: ").strip()

    while not name:
        print("Name cannot be empty.")
        name = input("Enter your name: ").strip()

    while True:
        try:
            bid = int(input("Enter your bid amount (₹): "))

            if bid <= 0:
                print("Bid must be greater than zero.")
            else:
                break

        except ValueError:
            print("Please enter a valid number.")

    bids[name] = bid

    another_bidder = input(
        "\nAre there any other bidders? Type 'yes' or 'no': "
    ).lower().strip()

    while another_bidder not in ["yes", "no"]:
        print("Please enter yes or no.")
        another_bidder = input(
            "Are there any other bidders? Type 'yes' or 'no': "
        ).lower().strip()

    if another_bidder == "no":
        break

    os.system("cls" if os.name == "nt" else "clear")

find_highest_bidder(bids)
