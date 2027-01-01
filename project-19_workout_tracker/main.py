
import gspread
from google.oauth2.service_account import Credentials
from datetime import datetime

# Google Sheets API permissions
SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]


# Connect to Google Sheets
def connect_to_sheets():
    credentials = Credentials.from_service_account_file(
        "credentials.json",
        scopes=SCOPES
    )

    client = gspread.authorize(credentials)
    spreadsheet = client.open("Revanth Workout Tracker")
    sheet = spreadsheet.sheet1

    # Add column headings if the sheet is empty
    if not sheet.get_all_values():
        sheet.append_row([
            "Date",
            "Exercise",
            "Duration (minutes)",
            "Calories Burned"
        ])

    return sheet


# Add a new workout
def add_workout(sheet):
    print("\n========== ADD WORKOUT ==========")

    date = input("Enter workout date (YYYY-MM-DD) or press Enter for today: ")

    if not date:
        date = datetime.now().strftime("%Y-%m-%d")
    else:
        try:
            datetime.strptime(date, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format!")
            return

    exercise = input("Enter exercise name: ").strip()

    if not exercise:
        print("Exercise name cannot be empty!")
        return

    try:
        duration = int(input("Enter duration (minutes): "))
        calories = int(input("Enter calories burned: "))

        if duration <= 0 or calories < 0:
            print("Duration must be positive and calories cannot be negative!")
            return

    except ValueError:
        print("Please enter valid numbers!")
        return

    workout = [
        date,
        exercise,
        duration,
        calories
    ]

    sheet.append_row(workout)

    print("\nWorkout saved successfully!")


# View workout history
def view_workouts(sheet):
    print("\n========== WORKOUT HISTORY ==========")

    records = sheet.get_all_records()

    if not records:
        print("No workout records found.")
        return

    for index, workout in enumerate(records, start=1):
        print(f"\nWorkout {index}")
        print(f"Date: {workout['Date']}")
        print(f"Exercise: {workout['Exercise']}")
        print(f"Duration: {workout['Duration (minutes)']} minutes")
        print(f"Calories: {workout['Calories Burned']}")


# Display workout statistics
def show_statistics(sheet):
    print("\n========== WORKOUT STATISTICS ==========")

    records = sheet.get_all_records()

    if not records:
        print("No workout data available.")
        return

    total_workouts = len(records)
    total_duration = sum(
        int(record["Duration (minutes)"]) for record in records
    )
    total_calories = sum(
        int(record["Calories Burned"]) for record in records
    )

    print(f"Total workouts: {total_workouts}")
    print(f"Total workout duration: {total_duration} minutes")
    print(f"Total calories burned: {total_calories}")
    print(f"Average workout duration: {total_duration / total_workouts:.1f} minutes")


# Main application
def main():
    try:
        sheet = connect_to_sheets()
        print("\nSuccessfully connected to Google Sheets!")

        while True:
            print("\n========== WORKOUT TRACKER ==========")
            print("1. Add Workout")
            print("2. View Workout History")
            print("3. View Workout Statistics")
            print("4. Exit")

            choice = input("\nEnter your choice (1-4): ")

            if choice == "1":
                add_workout(sheet)

            elif choice == "2":
                view_workouts(sheet)

            elif choice == "3":
                show_statistics(sheet)

            elif choice == "4":
                print("\nThank you for using Workout Tracker!")
                break

            else:
                print("Invalid choice! Please select 1-4.")

    except FileNotFoundError:
        print("Error: credentials.json not found!")

    except Exception as error:
        print(f"An error occurred: {error}")


if __name__ == "__main__":
    main()
