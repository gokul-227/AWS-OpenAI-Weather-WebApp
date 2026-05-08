"""Unit tests for weather service."""
import unittest
from unittest.mock import patch, Mock
from weather import WeatherService

class TestWeatherService(unittest.TestCase):
    def setUp(self):
        self.weather_service = WeatherService()
        
    @patch('requests.get')
    def test_get_city_coordinates_success(self, mock_get):
        # Mock successful API response
        mock_response = Mock()
        mock_response.json.return_value = {
            "results": [{
                "latitude": 51.5074,
                "longitude": -0.1278
            }]
        }
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response
        
        lat, lon = self.weather_service.get_city_coordinates("London")
        self.assertEqual(lat, 51.5074)
        self.assertEqual(lon, -0.1278)
        
    @patch('requests.get')
    def test_get_city_coordinates_not_found(self, mock_get):
        # Mock API response for city not found
        mock_response = Mock()
        mock_response.json.return_value = {"results": []}
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response
        
        with self.assertRaises(ValueError):
            self.weather_service.get_city_coordinates("NonexistentCity")
            
    @patch('requests.get')
    def test_get_weather_success(self, mock_get):
        # Mock successful weather API response
        mock_response = Mock()
        mock_response.json.return_value = {
            "current_weather": {
                "temperature": 20.5,
                "windspeed": 10.2,
                "weathercode": 0
            }
        }
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response
        
        weather = self.weather_service.get_weather(51.5074, -0.1278)
        self.assertEqual(weather["temperature"], 20.5)
        self.assertEqual(weather["windspeed"], 10.2)
        self.assertEqual(weather["weathercode"], 0)
        
    def test_get_weather_description(self):
        # Test weather code descriptions
        self.assertEqual(
            self.weather_service.get_weather_description(0),
            "Clear sky"
        )
        self.assertEqual(
            self.weather_service.get_weather_description(95),
            "Thunderstorm"
        )
        self.assertEqual(
            self.weather_service.get_weather_description(999),
            "Unknown"
        )

if __name__ == '__main__':
    unittest.main()