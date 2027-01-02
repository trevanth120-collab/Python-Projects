# Project 26 – Automated Data Entry System

## Project Overview

A Python automation project that reads customer records from an Excel spreadsheet and automatically enters the information into a web registration form using Selenium.

The project demonstrates how repetitive manual data-entry tasks can be automated using Python.

## Project Demo

A screen recording demonstrating automated Excel data entry,
Chrome browser interaction, and successful form submissions.

**Project Demo:** [▶ Watch Automated Data Entry System Demo](https://drive.google.com/file/d/1bCI_ToHTrBlKw-pVvFxzLXOOr_hP0TpJ/view?usp=sharing)

## Features

- Reads customer records from Excel files.
- Automates Chrome browser using Selenium.
- Automatically fills registration form fields.
- Submits customer records.
- Verifies successful form submissions.
- Handles missing data and browser errors.
- Generates an execution report in CSV format.

## Technologies Used

- Python
- Pandas
- OpenPyXL
- Selenium
- HTML
- Google Chrome

## Project Structure

```text
project-26_automated_data_entry/
│
├── main.py
├── create_sample_data.py
├── data.xlsx
├── form.html
├── requirements.txt
├── .gitignore
├── README.md
└── execution_report.csv (generated)
```

## Installation

1. Clone the repository.
2. Navigate to the project directory.
3. Create and activate a virtual environment.
4. Install the dependencies:

```bash
pip install -r requirements.txt
```

## How to Run

First, generate the sample Excel file:

```bash
python create_sample_data.py
```

Then execute the automation:

```bash
python main.py
```

Chrome will open automatically, fill the form using Excel records, submit each record and verify the result.

## Execution Report

After processing, the application generates:

`execution_report.csv`

The report contains customer names, email addresses and submission statuses.

## Concepts Learned

- Python file handling
- Excel data processing
- Pandas DataFrames
- Browser automation
- Selenium WebDriver
- HTML form interaction
- Exception handling
- CSV report generation

## Project Purpose

This project demonstrates practical browser automation and data processing by reducing repetitive manual data-entry work.

**Note:** This is a local demonstration using fictional customer records and a locally hosted HTML form.

## Author

T Revanth

GitHub: https://github.com/trevanth120-collab