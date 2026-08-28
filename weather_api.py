import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")


def get_weather(city):
    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    response = requests.get(url, params=params, timeout=10)

    if response.status_code == 200:
        return response.json()

    elif response.status_code == 401:
        raise Exception("Invalid API key.")

    elif response.status_code == 404:
        raise Exception("City not found.")

    else:
        raise Exception("Unable to fetch weather data.")


if __name__ == "__main__":
    data = get_weather("Hyderabad")

    print("City:", data["name"])
    print("Temperature:", data["main"]["temp"], "°C")
    print("Humidity:", data["main"]["humidity"], "%")
    print("Weather:", data["weather"][0]["description"])
    print("Wind Speed:", data["wind"]["speed"], "m/s")