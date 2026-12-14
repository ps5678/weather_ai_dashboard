# AI Weather Dashboard

An interactive weather dashboard built with **Streamlit**, **OpenWeather API**, and **LangChain**. It displays real-time weather conditions, a 5-day forecast, an interactive city map, and an AI Weather & Lifestyle Assistant that provides practical clothing, travel, and outdoor activity recommendations.

## Features

* **Real-Time Weather Metrics:** Displays current temperature, "feels like" temperature, humidity, wind speed, weather conditions, and sunrise/sunset times for any city.
* **Interactive Location Map:** Plots the searched city's coordinates on an interactive map.
* **5-Day Forecast:** Shows daily temperature, rain probability, and expected weather conditions sampled at 24-hour intervals.
* **AI Weather Assistant:** Powered by LangChain and Groq (`openai/gpt-oss-120b`), the agent uses custom tools to fetch live weather and forecast data before answering questions about clothing, travel, or outdoor activities like trekking.

## Project Structure

```text
WEATHER_AI_DASHBOARD/
├── app.py               # Main Streamlit dashboard UI
├── weather_service.py   # OpenWeather API integration (current weather & 5-day forecast)
├── agent.py             # LangChain AI agent and weather tools
├── requirements.txt     # Python dependencies
├── .env                 # Environment variables (API keys)
└── .gitignore           # Ignored files and folders
