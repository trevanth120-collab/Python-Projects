# Project 20 – Email Automation System 📧

A Python-based Email Automation System that sends emails automatically using Gmail SMTP. Users can enter a recipient email address, subject, and custom message through the terminal.

## 🚀 Features

- Send emails automatically using Python.
- Enter recipient email dynamically.
- Customize the email subject and message.
- Securely store Gmail credentials using environment variables.
- Use Gmail SMTP with TLS encryption.
- Handle email-sending errors.

## 🛠️ Technologies Used

- Python
- SMTP (`smtplib`)
- `email.message.EmailMessage`
- `python-dotenv`
- Gmail SMTP

## 📂 Project Structure

```text
project-20_email_automation/
│
├── main.py
├── requirements.txt
├── .env
├── .gitignore
├── README.md
└── screenshots/
    └── output.png
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/trevanth120-collab/Python-Projects.git
```

### 2. Navigate to the project folder

```bash
cd Python-Projects/project-20_email_automation
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Gmail credentials

Create a `.env` file in the project folder:

```env
EMAIL_ADDRESS=your_gmail@gmail.com
EMAIL_PASSWORD=your_16_character_app_password
```

Use a Google App Password instead of your regular Gmail password. Keep this file private.

### 7. Run the application

```bash
python main.py
```

## 💻 Sample Output

```text
===== EMAIL AUTOMATION SYSTEM =====

Enter receiver email: receiver@gmail.com
Enter email subject: Test Email
Enter email message: Hello! This is an automated email.

Email sent successfully!
```

## 🔄 How It Works

1. Loads Gmail credentials from the `.env` file.
2. Collects the recipient's email, subject, and message.
3. Creates an email using `EmailMessage`.
4. Connects to Gmail SMTP server.
5. Starts a secure TLS connection.
6. Authenticates using the Gmail App Password.
7. Sends the email and displays the result.

## 📚 Python Concepts Practiced

- Functions
- User input
- Environment variables
- Exception handling
- SMTP email communication
- Email message creation
- Secure credential management

## 🔐 Security

- Credentials are stored in `.env`.
- `.env` and virtual environment folders are excluded through `.gitignore`.
- Never upload your Gmail App Password to GitHub.

## 👨‍💻 Author

**T Revanth**

GitHub: [@trevanth120-collab](https://github.com/trevanth120-collab)

LinkedIn: [Thokala Revanth](https://linkedin.com/in/thokalarevanth)

---