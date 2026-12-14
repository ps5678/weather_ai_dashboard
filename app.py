#**************************************** frontend ***********************************
 
import streamlit as st
import pandas as pd
from weather_service import get_current_weather, get_5day_forecast
from agent import ask_weather_agent
 
st.set_page_config(page_title="AI Weather Dashboard", page_icon="🌤️", layout="wide")
st.title("Weather Dashboard")
 
# Search Bar
city = st.text_input("Search Any City", value = "Dehradun")
 
if city:
    current = get_current_weather(city)
 
    if "error" in current:
        st.error(current["error"])
 
    else:
        # Current Weather Metrics  
        st.subheader(f"Current Weather in {current['city']}, {current['country']}")
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Temperature", f"{current['temp']} °C", f"Feels like {current['feels_like']} °C")
        col2.metric("Humidity", f"{current['humidity']}%")
        col3.metric("Wind Speed", f"{current['wind_speed']} m/s")
        col4.metric("Condition", current["description"])
 
        st.caption(f"Sunrise: {current['sunrise']}  |  Sunset: {current['sunset']}")
 
        # Map & 5-Day Forecast Side-by-Side
        left_col, right_col = st.columns([1, 1])
       
        with left_col:
            st.subheader("📍 City Location")
            map_data = pd.DataFrame({"lat": [current["lat"]], "lon": [current["lon"]]})
            st.map(map_data, zoom=10)
           
        with right_col:
            st.subheader("5-Day Forecast")
            forecast = get_5day_forecast(city)
            if forecast:
                df = pd.DataFrame(forecast)
                df.columns = ["Date", "Temp (°C)", "Rain Chance (%)", "Condition"]
                st.dataframe(df, use_container_width=True, hide_index=True)
 
st.divider()
 
# 4. AI Agent Assistant Section
st.subheader("Ask the Weather AI Agent")
st.write("Ask questions like: *'Can I go trekking tomorrow in Dehradun?'* or *'What should I wear today?'*")
 
user_question = st.text_input("Your Question:")
if st.button("Ask Agent") and user_question:
    with st.spinner("Checking weather data and analyzing..."):
        answer = ask_weather_agent(user_question, default_city=city)
        st.success(answer)
 
 