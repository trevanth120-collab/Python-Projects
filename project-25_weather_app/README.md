# Project 25 – Python Weather App

A Python-based Weather Application that retrieves current weather information for any supported city using the Open-Meteo API.

## Features

- Search weather by city name.
- Display current temperature.
- Display feels-like temperature.
- Show humidity percentage.
- Show wind speed.
- Display weather conditions.
- Handle invalid city names.
- Handle API connection errors.
- No API key required.

## Technologies Used

- Python
- Requests
- Open-Meteo Geocoding API
- Open-Meteo Weather API

## Project Structure

```text
project-25_weather_app/
│
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
└── screenshots/
    └── output.png
```

## Installation

Install the required library:

```bash
pip install -r requirements.txt
```

## Run the Project

```bash
python main.py
```

## Sample Input

```text
Enter city name: Hyderabad
```

## Sample Output

```text
========== WEATHER REPORT ==========
City: Hyderabad
Country: India
Temperature: 28.2 °C
Feels Like: 29.4 °C
Humidity: 40%
Wind Speed: 8.2 km/h
Weather: Clear sky
====================================
```

*Note: Weather values change depending on the time and API response. The above values are from a sample test.*

## How It Works

1. User enters a city name.
2. The Geocoding API finds the city's latitude and longitude.
3. The Weather API retrieves current weather information.
4. Python processes the JSON response.
5. Weather information is displayed in the terminal.

## Python Concepts Practiced

- Functions
- Dictionaries
- Conditional statements
- Exception handling
- API integration
- HTTP requests
- JSON data handling
- Input validation

## API Used

Open-Meteo: https://open-meteo.com/

## Author

T Revanth