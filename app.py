"""Streamlit weather application using Open-Meteo API."""
import streamlit as st
from weather import WeatherService

def main():
    st.set_page_config(
        page_title="Weather App",
        page_icon="🌤️",
        layout="centered"
    )
    
    st.title("🌤️ Weather App")
    st.write("Enter a city name to get its current weather information.")
    
    # Initialize weather service
    weather_service = WeatherService()
    
    # City input
    city = st.text_input("City name", "")
    
    if city:
        try:
            # Get coordinates
            with st.spinner("Getting city coordinates..."):
                lat, lon = weather_service.get_city_coordinates(city)
            
            # Get weather
            with st.spinner("Fetching weather data..."):
                weather_data = weather_service.get_weather(lat, lon)
            
            # Display results in a nice card
            st.success(f"Weather information for {city}")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.metric(
                    label="Temperature",
                    value=f"{weather_data['temperature']}°C"
                )
                
            with col2:
                st.metric(
                    label="Wind Speed",
                    value=f"{weather_data['windspeed']} km/h"
                )
            
            # Weather description
            weather_desc = weather_service.get_weather_description(
                weather_data['weathercode']
            )
            st.info(f"Current conditions: {weather_desc}")
            
            # Show location on map
            st.map(data={"lat": [lat], "lon": [lon]})
            
        except ValueError as e:
            st.error(str(e))
        except Exception as e:
            st.error(f"An unexpected error occurred: {str(e)}")

if __name__ == "__main__":
    main()