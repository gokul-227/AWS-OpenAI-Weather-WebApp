"""Weather module for fetching weather data from Open-Meteo API."""
import requests
from typing import Dict, Any, Tuple

class WeatherService:
    """Service for interacting with Open-Meteo API."""
    
    def __init__(self):
        self.geocoding_base_url = "https://geocoding-api.open-meteo.com/v1/search"
        self.weather_base_url = "https://api.open-meteo.com/v1/forecast"
    
    def get_city_coordinates(self, city: str) -> Tuple[float, float]:
        """Get latitude and longitude for a city name.
        
        Args:
            city: Name of the city to search for
            
        Returns:
            Tuple containing (latitude, longitude)
            
        Raises:
            ValueError: If city is not found or API request fails
        """
        params = {
            "name": city,
            "count": 1,
            "language": "en",
            "format": "json"
        }
        
        try:
            response = requests.get(self.geocoding_base_url, params=params)
            response.raise_for_status()
            data = response.json()
            
            if not data.get("results"):
                raise ValueError(f"City '{city}' not found")
                
            location = data["results"][0]
            return location["latitude"], location["longitude"]
            
        except requests.RequestException as e:
            raise ValueError(f"Failed to get coordinates for {city}: {str(e)}")
    
    def get_weather(self, latitude: float, longitude: float) -> Dict[str, Any]:
        """Get current weather for given coordinates.
        
        Args:
            latitude: Location latitude
            longitude: Location longitude
            
        Returns:
            Dictionary containing weather data
            
        Raises:
            ValueError: If API request fails
        """
        params = {
            "latitude": latitude,
            "longitude": longitude,
            "current_weather": True,
            "timezone": "auto"
        }
        
        try:
            response = requests.get(self.weather_base_url, params=params)
            response.raise_for_status()
            data = response.json()
            
            return {
                "temperature": data["current_weather"]["temperature"],
                "windspeed": data["current_weather"]["windspeed"],
                "weathercode": data["current_weather"]["weathercode"]
            }
            
        except requests.RequestException as e:
            raise ValueError(f"Failed to get weather data: {str(e)}")
    
    def get_weather_description(self, weathercode: int) -> str:
        """Convert weather code to human-readable description."""
        weather_codes = {
            0: "Clear sky",
            1: "Mainly clear",
            2: "Partly cloudy",
            3: "Overcast",
            45: "Foggy",
            48: "Depositing rime fog",
            51: "Light drizzle",
            53: "Moderate drizzle",
            55: "Dense drizzle",
            61: "Slight rain",
            63: "Moderate rain",
            65: "Heavy rain",
            71: "Slight snow fall",
            73: "Moderate snow fall",
            75: "Heavy snow fall",
            77: "Snow grains",
            80: "Slight rain showers",
            81: "Moderate rain showers",
            82: "Violent rain showers",
            85: "Slight snow showers",
            86: "Heavy snow showers",
            95: "Thunderstorm",
            96: "Thunderstorm with slight hail",
            99: "Thunderstorm with heavy hail",
        }
        return weather_codes.get(weathercode, "Unknown")