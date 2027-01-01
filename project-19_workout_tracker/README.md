
# Project 19 - Workout Tracker with Google Sheets

A Python-based Workout Tracker that records exercise activities, stores workout information in Google Sheets, and calculates workout statistics automatically.

## Features

- Add workout details.
- Automatically record today's date.
- Store workout records in Google Sheets.
- View complete workout history.
- Calculate total workouts.
- Calculate total workout duration.
- Calculate total calories burned.
- Calculate average workout duration.
- Input validation and error handling.

## Technologies Used

- Python
- Google Sheets API
- Google Drive API
- gspread
- Google Authentication
- python-dotenv

## How It Works

1. Connects to Google Sheets using a Google service account.
2. Collects workout details from the user.
3. Saves workout information to Google Sheets.
4. Retrieves saved workout records.
5. Calculates workout statistics.

## Installation

Clone the repository:

```bash
git clone https://github.com/trevanth120-collab/Python-Projects.git
```

Navigate to the project:

```bash
cd Python-Projects/project-19_workout_tracker
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Google Sheets Setup

1. Enable Google Sheets API and Google Drive API.
2. Create a Google Cloud service account.
3. Download its JSON credentials.
4. Rename the file to `credentials.json`.
5. Place it inside the project folder.
6. Create a Google Sheet named `Revanth Workout Tracker`.
7. Share the sheet with the service account email.

**Important:** Never upload `credentials.json` to GitHub.

## Run the Project

```bash
python main.py
```

## Application Menu

1. Add Workout
2. View Workout History
3. View Workout Statistics
4. Exit

## Screenshots

### Application Output

![Workout Tracker Output](screenshots/output.png)

### Google Sheets Records

![Google Sheets Records](screenshots/google_sheets.png)

## Concepts Learned

- Python functions
- Lists and dictionaries
- User input and validation
- Exception handling
- API integration
- Google Sheets automation
- Data retrieval and processing
- Basic statistics

## Author

T Revanth

GitHub: [trevanth120-collab](https://github.com/trevanth120-collab)
