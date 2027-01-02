
import requests
import csv
import os
import math
import smtplib
from datetime import datetime
from email.message import EmailMessage
from dotenv import load_dotenv

load_dotenv()

API_URL = "https://fakestoreapi.com/products"
HISTORY_FILE = "price_history.csv"


def get_product(product_id):
    try:
        response = requests.get(f"{API_URL}/{product_id}", timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException:
        print("Unable to fetch product details. Check your internet connection.")
        return None


def save_price_history(product, target_price):
    file_exists = os.path.exists(HISTORY_FILE)

    try:
        with open(HISTORY_FILE, "a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            if not file_exists:
                writer.writerow([
                    "Date",
                    "Product",
                    "Current Price",
                    "Target Price"
                ])

            writer.writerow([
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                product["title"],
                product["price"],
                target_price
            ])

    except OSError as error:
        print(f"Could not save price history: {error}")


def send_email_alert(product, target_price):
    email_address = os.getenv("EMAIL_ADDRESS")
    email_password = os.getenv("EMAIL_PASSWORD")
    receiver_email = os.getenv("RECEIVER_EMAIL")

    if not email_address or not email_password or not receiver_email:
        print("Email settings missing. Check your .env file.")
        return

    message = EmailMessage()
    message["Subject"] = f"Price Alert: {product['title']}"
    message["From"] = email_address
    message["To"] = receiver_email

    message.set_content(
        f"""Product Price Alert!

Product: {product['title']}
Current Price: ${product['price']}
Your Target Price: ${target_price}

The current price has reached your target price.
Check the product details in the Fake Store API demo.
"""
    )

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=15) as server:
            server.login(email_address, email_password)
            server.send_message(message)

        print("Email alert sent successfully!")

    except (smtplib.SMTPException, OSError) as error:
        print(f"Email could not be sent: {error}")


def track_price():
    try:
        product_id = int(input("Enter product ID (1-20): "))

        if not 1 <= product_id <= 20:
            print("Please enter a product ID between 1 and 20.")
            return

        target_price = float(input("Enter your target price ($): "))

        if not math.isfinite(target_price) or target_price < 0:
            print("Enter a valid positive target price.")
            return

    except ValueError:
        print("Please enter valid numbers.")
        return

    product = get_product(product_id)

    if not product:
        return

    current_price = float(product["price"])

    print("\n--- Product Details ---")
    print("Product:", product["title"])
    print(f"Current Price: ${current_price:.2f}")
    print(f"Target Price: ${target_price:.2f}")

    save_price_history(product, target_price)

    if current_price <= target_price:
        print("\nPrice Alert! Your target price has been reached.")
        send_email_alert(product, target_price)
    else:
        print("\nPrice is still above your target.")


def view_price_history():
    if not os.path.exists(HISTORY_FILE):
        print("\nNo price history available yet.")
        return

    try:
        with open(HISTORY_FILE, "r", newline="", encoding="utf-8") as file:
            reader = csv.reader(file)
            rows = list(reader)

        if len(rows) <= 1:
            print("\nNo price history available yet.")
            return

        print("\n--- Price History ---")

        for row in rows:
            print(" | ".join(row))

    except OSError as error:
        print(f"Could not read price history: {error}")


def main():
    while True:
        print("\n========== PRODUCT PRICE TRACKER ==========")
        print("1. Track Product Price")
        print("2. View Price History")
        print("3. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            track_price()

        elif choice == "2":
            view_price_history()

        elif choice == "3":
            print("Thank you for using Product Price Tracker!")
            break

        else:
            print("Invalid choice. Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()
