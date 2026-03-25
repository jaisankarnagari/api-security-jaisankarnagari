# weather.py

import os
import requests
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def get_weather(city: str):
    if not API_KEY:
        raise ValueError("Missing OpenWeather API key. Please set OPENWEATHER_API_KEY in .env")

    try:
        response = requests.get(BASE_URL, params={"q": city, "appid": API_KEY})
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching weather data: {e}")
        return {"error": "Weather service unavailable"}

# Example call
if __name__ == "__main__":
    city = "Bengaluru"   # You can change this
    weather = get_weather(city)
    print(weather)
