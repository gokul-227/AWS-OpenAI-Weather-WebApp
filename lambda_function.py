"""AWS Lambda function for weather API."""
import json
import boto3
from weather import WeatherService

def lambda_handler(event, context):
    """Lambda handler for weather API requests."""
    try:
        # Parse the request
        if event.get('httpMethod') == 'GET':
            query_params = event.get('queryStringParameters', {})
            city = query_params.get('city') if query_params else None
            
            if not city:
                return {
                    'statusCode': 400,
                    'headers': {
                        'Content-Type': 'application/json',
                        'Access-Control-Allow-Origin': '*',
                        'Access-Control-Allow-Headers': 'Content-Type',
                        'Access-Control-Allow-Methods': 'GET, POST, OPTIONS'
                    },
                    'body': json.dumps({'error': 'City parameter is required'})
                }
            
            # Get weather data
            weather_service = WeatherService()
            lat, lon = weather_service.get_city_coordinates(city)
            weather_data = weather_service.get_weather(lat, lon)
            weather_desc = weather_service.get_weather_description(weather_data['weathercode'])
            
            response_data = {
                'city': city,
                'coordinates': {'latitude': lat, 'longitude': lon},
                'weather': {
                    'temperature': weather_data['temperature'],
                    'windspeed': weather_data['windspeed'],
                    'description': weather_desc
                }
            }
            
            return {
                'statusCode': 200,
                'headers': {
                    'Content-Type': 'application/json',
                    'Access-Control-Allow-Origin': '*',
                    'Access-Control-Allow-Headers': 'Content-Type',
                    'Access-Control-Allow-Methods': 'GET, POST, OPTIONS'
                },
                'body': json.dumps(response_data)
            }
            
        elif event.get('httpMethod') == 'OPTIONS':
            return {
                'statusCode': 200,
                'headers': {
                    'Access-Control-Allow-Origin': '*',
                    'Access-Control-Allow-Headers': 'Content-Type',
                    'Access-Control-Allow-Methods': 'GET, POST, OPTIONS'
                },
                'body': ''
            }
            
    except ValueError as e:
        return {
            'statusCode': 404,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'
            },
            'body': json.dumps({'error': str(e)})
        }
    except Exception as e:
        return {
            'statusCode': 500,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'
            },
            'body': json.dumps({'error': f'Internal server error: {str(e)}'})
        }