import os
import requests
import pandas as pd
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()
API_KEY = os.getenv("OPENWEATHER_API_KEY")

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    params = {"q": city, "appid": API_KEY}
    response = requests.get(BASE_URL, params=params)

    # Handle errors gracefully
    if response.status_code == 429:
        return {"error": "Rate limit exceeded. Please wait before trying again."}
    elif response.status_code != 200:
        return {"error": f"API request failed with status {response.status_code}"}

    return response.json()

def weather_to_table(data):
    """Flatten JSON response into a table-friendly dict."""
    if "error" in data:
        return pd.DataFrame([{"Error": data["error"]}])

    flattened = {
        "City": data.get("name"),
        "Country": data["sys"].get("country"),
        "Longitude": data["coord"].get("lon"),
        "Latitude": data["coord"].get("lat"),
        "Weather": data["weather"][0].get("main"),
        "Description": data["weather"][0].get("description"),
        "Temperature (K)": data["main"].get("temp"),
        "Feels Like (K)": data["main"].get("feels_like"),
        "Temp Min (K)": data["main"].get("temp_min"),
        "Temp Max (K)": data["main"].get("temp_max"),
        "Pressure (hPa)": data["main"].get("pressure"),
        "Humidity (%)": data["main"].get("humidity"),
        "Visibility (m)": data.get("visibility"),
        "Wind Speed (m/s)": data["wind"].get("speed"),
        "Wind Direction (°)": data["wind"].get("deg"),
        "Wind Gust (m/s)": data["wind"].get("gust"),
        "Cloudiness (%)": data["clouds"].get("all"),
        "Sunrise (epoch)": data["sys"].get("sunrise"),
        "Sunset (epoch)": data["sys"].get("sunset"),
        "Timezone (s)": data.get("timezone"),
        "Weather Code": data.get("cod")
    }
    return pd.DataFrame([flattened])

# Example call
if __name__ == "__main__":
    city = "Bengaluru"

    # ❌ Removed: print(f"Fetching weather for: {city}...")
    # ✅ Privacy note:
    # Do not log user location data to the console.
    # Logging identifiable information such as a patient's city can expose sensitive data.
    # Under GDPR (General Data Protection Regulation) and HIPAA (Health Insurance Portability and Accountability Act),
    # organizations must minimize data collection and avoid unnecessary disclosure of personal or health-related information.

    weather = get_weather(city)
    df = weather_to_table(weather)
    print(df)
