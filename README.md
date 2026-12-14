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
```

## 🛠️ Prerequisites

* Python 3.9 or higher
* An [OpenWeather API Key](https://openweathermap.org)
* A [Groq API Key](https://groq.com) (or Google Gemini API Key if switching models in `agent.py`)

## 🚀 Installation & Setup

1. **Clone the repository (or navigate to your project folder):**
   ```bash
   git clone https://github.com/ps5678/weather_ai_dashboard.git
   cd WEATHER_AI_DASHBOARD
   ```

2. **Create and activate a virtual environment:**
   * **Command Prompt (Windows):**
     ```cmd
     python -m venv venv
     venv\Scripts\activate.bat
     ```
   * **PowerShell (Windows):**
     ```powershell
     python -m venv venv
     .\venv\Scripts\Activate.ps1
     ```
   * **macOS / Linux:**
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables:**
   Create a `.env` file in the root directory and add your API keys:
   ```env
   OPENWEATHER_API_KEY=your_openweather_api_key_here
   GROQ_API_KEY=your_groq_api_key_here
   ```

## 💻 Running the App

Start the Streamlit server from your activated virtual environment:

```bash
streamlit run app.py
```

The app will open automatically in your default web browser at `http://localhost:8501`.

## 💬 Example AI Agent Prompts

* *"Can I go trekking tomorrow in Dehradun?"*
* *"What should I wear today?"*
* *"Is it going to rain over the next few days?"*
