# Project 21 – Python Web Scraper 🌐

A Python-based Web Scraper that automatically extracts useful information from websites, including page titles, meta descriptions, and headings. The extracted information is displayed in the terminal and exported to a CSV file.

## 🚀 Features

- Scrape information from websites using their URLs.
- Extract website page titles.
- Extract meta descriptions.
- Collect H1, H2, and H3 headings.
- Display extracted information in the terminal.
- Export scraped information to a CSV file.
- Handle invalid URLs and connection errors.
- Use request timeouts to avoid waiting indefinitely.

## 🛠️ Technologies Used

- Python
- Requests
- BeautifulSoup4
- CSV module

## 📂 Project Structure

```text
project-21_web_scraper/
│
├── main.py
├── requirements.txt
├── .gitignore
├── README.md
├── scraped_data.csv
├── screenshots/
│   └── output.png
└── venv/
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/trevanth120-collab/Python-Projects.git
```

### 2. Navigate to the project folder

```bash
cd Python-Projects/project-21_web_scraper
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

### 6. Run the application

```bash
python main.py
```

Enter a website URL when prompted.

## 💻 Sample Output

```text
========================================
       PYTHON WEB SCRAPER
========================================
Enter website URL: https://www.python.org

Connecting to website...

===== WEBSITE INFORMATION =====
Website: https://www.python.org
Title: Welcome to Python.org
Description: The official home of the Python Programming Language

===== HEADINGS =====
1. Functions Defined
2. All the Flow You’d Expect
3. Compound Data Types
4. Intuitive Interpretation
5. Quick & Easy to Learn
6. Get Started
7. Download
8. Docs
9. Jobs
10. Latest News

Data saved successfully to scraped_data.csv
```

## 🔄 How It Works

1. Accepts a website URL from the user.
2. Sends an HTTP GET request using the Requests library.
3. Receives the website's HTML content.
4. Parses the HTML using BeautifulSoup.
5. Extracts the page title and meta description.
6. Collects H1, H2, and H3 headings.
7. Displays the extracted information.
8. Exports the results into `scraped_data.csv`.

## 📚 Python Concepts Practiced

- Functions
- User input and validation
- Lists and loops
- Exception handling
- HTTP requests
- HTML parsing
- CSV file handling
- External Python libraries

## 🔐 Responsible Scraping

- Respect website terms of service and robots.txt rules.
- Avoid sending excessive requests.
- Scrape only publicly accessible information.
- Some websites may block automated requests or require JavaScript rendering.

## 👨‍💻 Author

**T Revanth**

GitHub: [@trevanth120-collab](https://github.com/trevanth120-collab)

LinkedIn: [Thokala Revanth](https://linkedin.com/in/thokalarevanth)

---

