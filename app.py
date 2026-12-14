import streamlit as st
import requests
import pandas as pd

st.set_page_config(page_title="Weather App", page_icon="🌤️")
st.title("🌤️ Weather Conditions App")
st.write("Enter any city name to see live weather!")

# City Input
city = st.text_input("Enter City Name", "Islamabad")

if st.button("Get Weather"):
    # Step 1: Get Latitude & Longitude of City
    geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1&language=en&format=json"
    geo_res = requests.get(geo_url).json()

    if "results" in geo_res:
        lat = geo_res["results"][0]["latitude"]
        lon = geo_res["results"][0]["longitude"]
        country = geo_res["results"][0]["country"]
        city_name = geo_res["results"][0]["name"]

        # Step 2: Get Weather Data
        weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,relative_humidity_2m,apparent_temperature,precipitation,weather_code,wind_speed_10m&daily=temperature_2m_max,temperature_2m_min&timezone=auto"
        data = requests.get(weather_url).json()
        current = data["current"]
        daily = data["daily"]

        st.success(f"Weather in {city_name}, {country}")

        # Show 3 boxes
        col1, col2, col3 = st.columns(3)
        col1.metric("🌡️ Temperature", f"{current['temperature_2m']}°C")
        col2.metric("💧 Humidity", f"{current['relative_humidity_2m']}%")
        col3.metric("💨 Wind Speed", f"{current['wind_speed_10m']} km/h")

        st.write(f"*Feels Like:* {current['apparent_temperature']}°C")
        st.write(f"*Rain:* {current['precipitation']} mm")

        # Weather Condition
        code = current['weather_code']
        if code == 0:
            st.write("### ☀️ Clear Sky")
        elif code in [1, 2, 3]:
            st.write("### ⛅ Cloudy")
        elif code in [51, 53, 55, 61, 63, 65]:
            st.write("### 🌧️ Rainy")
        elif code in [71, 73, 75, 77]:
            st.write("### ❄️ Snowy")
        else:
            st.write("### 🌥️ Partly Cloudy")

        # 7 Day Forecast Chart
        st.subheader("📊 7-Day Forecast")
        df = pd.DataFrame({
            "Date": daily["time"],
            "Max Temp": daily["temperature_2m_max"],
            "Min Temp": daily["temperature_2m_min"]
        })
        st.line_chart(df.set_index("Date"))

    else:
        st.error("City not found! Try another name.")
