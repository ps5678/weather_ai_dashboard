import os
import requests
from datetime import datetime
from dotenv import load_dotenv
 
load_dotenv()  #helps to read the env securely
API_KEY = os.getenv("OPENWEATHER_API_KEY")
# BASE_URL = "https://openweathermap.org"
 
def get_current_weather(city: str) -> dict:
    """Fetches current weather, coordinates, and sunrise/sunset for a city."""
    host = "api." + "openweathermap.org"
    path = "/data/2.5/weather"
    url = f"https://{host}{path}?q={city}&appid={API_KEY}&units=metric"
 
    response = requests.get(url)
 
    if response.status_code == 404:
        return {"error": f"City '{city}' not found. Please check the spelling and try again."}
    elif response.status_code != 200:
        return {"error": f"Status {response.status_code}: {response.text}"}
 
   
    data = response.json()
    return {
        "city": data["name"],
        "country": data["sys"]["country"],
        "temp": round(data["main"]["temp"], 1),
        "feels_like": round(data["main"]["feels_like"], 1),
        "humidity": data["main"]["humidity"],
        "wind_speed": data["wind"]["speed"],
        "description": data["weather"][0]["description"].title(),
        "sunrise": datetime.fromtimestamp(data["sys"]["sunrise"]).strftime("%I:%M %p"),
        "sunset": datetime.fromtimestamp(data["sys"]["sunset"]).strftime("%I:%M %p"),
        "lat": data["coord"]["lat"],
        "lon": data["coord"]["lon"]
    }
 
 
def get_5day_forecast(city: str) ->  list:
    """Fetches 5-day forecast (sampled every 24 hours)."""
    host = "api." + "openweathermap.org"
    path = "/data/2.5/forecast"
    url = f"https://{host}{path}?q={city}&appid={API_KEY}&units=metric"
 
    response = requests.get(url)
 
    if response.status_code != 200:
        return []
 
    data = response.json()
    daily_forecast = []
 
    # OpenWeather returns data every 3 hours (8 intervals = 24 hours)
    for item in data["list"][::8]:
        daily_forecast.append({
            "date": item["dt_txt"].split(" ")[0],
            "temp": round(item["main"]["temp"], 1),
            "rain_chance": round(item.get("pop", 0) * 100),
            "condition": item["weather"][0]["description"].title()
        })
    return daily_forecast


 