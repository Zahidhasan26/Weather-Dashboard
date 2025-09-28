import requests
import os
import streamlit as st
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class WeatherAPI:
    def __init__(self):
        # Try Streamlit secrets first, then environment variables
        try:
            self.api_key = st.secrets["OPENWEATHER_API_KEY"]
        except (KeyError, FileNotFoundError):
            self.api_key = os.getenv('OPENWEATHER_API_KEY')
        
        if not self.api_key:
            st.error("⚠️ OpenWeatherMap API key not found! Please add it to your secrets.")
            st.stop()
            
        self.base_url = "https://api.openweathermap.org/data/2.5/weather"
        
    def get_weather(self, city):
        """Fetch weather data for a single city"""
        try:
            params = {
                'q': city,
                'units': 'metric',
                'appid': self.api_key
            }
            response = requests.get(self.base_url, params=params)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            print(f"Error fetching weather for {city}: {e}")
            return None
    
    def get_multiple_cities_weather(self, cities):
        """Fetch weather data for multiple cities"""
        weather_data = []
        for city in cities:
            data = self.get_weather(city)
            if data:
                weather_info = {
                    'name': city,
                    'temp': data['main']['temp'],
                    'humidity': data['main']['humidity'],
                    'feels_like': data['main']['feels_like'],
                    'wind_speed': data['wind']['speed'],
                    'description': data['weather'][0]['description'],
                    'pressure': data['main']['pressure'],
                    'visibility': data.get('visibility', 'N/A'),
                    'country': data['sys']['country']
                }
                weather_data.append(weather_info)
        return weather_data