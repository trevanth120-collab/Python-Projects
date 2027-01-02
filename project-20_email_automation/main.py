import os
import smtplib
from email.message import EmailMessage
from dotenv import load_dotenv

load_dotenv()

EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")


def send_email():
    receiver = input("Enter receiver email: ")
    subject = input("Enter email subject: ")
    body = input("Enter email message: ")

    message = EmailMessage()
    message["From"] = EMAIL_ADDRESS
    message["To"] = receiver
    message["Subject"] = subject
    message.set_content(body)

    try:
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            server.send_message(message)

        print("\nEmail sent successfully!")

    except Exception as error:
        print(f"\nFailed to send email: {error}")


def main():
    print("===== EMAIL AUTOMATION SYSTEM =====")
    send_email()


if __name__ == "__main__":
    main()