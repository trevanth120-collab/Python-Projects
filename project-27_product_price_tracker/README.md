# Project 27 – Product Price Tracker

A Python-based product price tracking application that fetches product information, compares current prices against user-defined target prices, stores price history, and sends Gmail notifications when the target price is reached.

## Features

- Fetches product information using Fake Store API.
- Tracks product prices using product IDs.
- Compares current prices with target prices.
- Sends Gmail email alerts when the target price is reached.
- Stores price history in a CSV file.
- Displays previously tracked price records.
- Validates user inputs.
- Uses environment variables to protect email credentials.

## Technologies Used

- Python
- Requests
- CSV
- SMTP
- Gmail App Password
- Python Dotenv
- Fake Store API

## Project Structure

```text
project-27_product_price_tracker/
│
├── main.py
├── requirements.txt
├── .env
├── .gitignore
├── price_history.csv
└── README.md
```

## Installation and Usage

1. Clone the repository.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file:

```env
EMAIL_ADDRESS=your_gmail@gmail.com
EMAIL_PASSWORD=your_app_password
RECEIVER_EMAIL=your_gmail@gmail.com
```

4. Run the application:

```bash
python main.py
```

5. Select an option from the menu and enter the product ID and target price.

## How It Works

1. The user enters a product ID and target price.
2. The application fetches product details from the Fake Store API.
3. It compares the current price with the target price.
4. If the current price is less than or equal to the target, an email notification is sent.
5. The tracking details are saved in a CSV file.
6. Users can view their previous price history.

## Important Note

This project uses the Fake Store API for demonstration and learning purposes. It does not track actual Amazon or other retailer prices, and it does not automatically monitor prices in the background.

## Security

Email credentials are stored in a local `.env` file. The `.env` file is excluded from Git using `.gitignore`.

## Author

**T Revanth**

GitHub: https://github.com/trevanth120-collab