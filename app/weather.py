
import os
import requests

from dotenv import load_dotenv

# Load API keys from .env
load_dotenv()


def get_weather(city: str):

    # Get OpenWeather API key
    api_key = os.getenv("OPENWEATHER_API_KEY")

    if not api_key:
        return {"error": "Weather API key is missing."}

    # OpenWeather API URL
    url = "https://api.openweathermap.org/data/2.5/weather"

    # API request parameters
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"
    }

    try:
        # Send request to OpenWeather
        response = requests.get(url, params=params, timeout=10)

        # Check for API errors
        response.raise_for_status()

        # Convert JSON response into Python dictionary
        data = response.json()

        # Extract weather information
        return {
            "city": data["name"],
            "country": data["sys"]["country"],
            "temperature": data["main"]["temp"],
            "conditions": data["weather"][0]["description"],
            "humidity": data["main"]["humidity"],
            "wind_speed": round(data["wind"]["speed"] * 3.6, 2)
        }

    except requests.exceptions.HTTPError:
        return {"error": "City not found or weather API request failed."}

    except requests.exceptions.RequestException:
        return {"error": "Unable to connect to weather service."}
