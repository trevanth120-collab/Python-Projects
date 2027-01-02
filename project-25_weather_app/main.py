
import requests


def get_city_coordinates(city):
    """Find latitude and longitude using city name."""

    url = "https://geocoding-api.open-meteo.com/v1/search"

    params = {
        "name": city,
        "count": 1,
        "language": "en",
        "format": "json"
    }

    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()

    data = response.json()

    if not data.get("results"):
        return None

    return data["results"][0]


def get_weather(latitude, longitude):
    """Fetch current weather information."""

    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": [
            "temperature_2m",
            "relative_humidity_2m",
            "apparent_temperature",
            "wind_speed_10m",
            "weather_code"
        ],
        "timezone": "auto"
    }

    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()

    return response.json()["current"]


def get_weather_description(code):
    """Convert weather code into readable description."""

    weather_codes = {
        0: "Clear sky",
        1: "Mainly clear",
        2: "Partly cloudy",
        3: "Overcast",
        45: "Fog",
        48: "Depositing rime fog",
        51: "Light drizzle",
        53: "Moderate drizzle",
        55: "Dense drizzle",
        61: "Slight rain",
        63: "Moderate rain",
        65: "Heavy rain",
        71: "Slight snowfall",
        73: "Moderate snowfall",
        75: "Heavy snowfall",
        80: "Slight rain showers",
        81: "Moderate rain showers",
        82: "Violent rain showers",
        95: "Thunderstorm",
        96: "Thunderstorm with slight hail",
        99: "Thunderstorm with heavy hail"
    }

    return weather_codes.get(code, "Unknown weather condition")


def main():
    print("\n===== PYTHON WEATHER APP =====")

    city = input("Enter city name: ").strip()

    if not city:
        print("City name cannot be empty.")
        return

    try:
        location = get_city_coordinates(city)

        if location is None:
            print("City not found. Please check the city name.")
            return

        weather = get_weather(
            location["latitude"],
            location["longitude"]
        )

        print("\n========== WEATHER REPORT ==========")
        print(f"City: {location['name']}")
        print(f"Country: {location.get('country', 'Unknown')}")
        print(f"Temperature: {weather['temperature_2m']} °C")
        print(f"Feels Like: {weather['apparent_temperature']} °C")
        print(f"Humidity: {weather['relative_humidity_2m']}%")
        print(f"Wind Speed: {weather['wind_speed_10m']} km/h")
        print(
            "Weather: "
            + get_weather_description(weather["weather_code"])
        )
        print("====================================")

    except requests.exceptions.Timeout:
        print("Request timed out. Please try again.")

    except requests.exceptions.RequestException as error:
        print(f"API connection error: {error}")

    except (KeyError, ValueError):
        print("Unexpected weather data received from the API.")


if __name__ == "__main__":
    main()
