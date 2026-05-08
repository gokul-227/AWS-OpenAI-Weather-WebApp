# Weather App

A Streamlit-based web application that displays weather information for any city using the Open-Meteo API. This application is designed to run on AWS Lambda using the free tier.

## Features

- City-based weather lookup
- Current temperature and wind speed display
- Weather condition description
- Interactive map showing the city location
- No API key required (uses Open-Meteo API)

## Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

## Installation

1. Clone this repository:
```bash
git clone <repository-url>
cd weather-app
```

2. Create a virtual environment (optional but recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install the required packages:
```bash
pip install -r requirements.txt
```

## Running the Application Locally

To run the application locally:

```bash
streamlit run app.py
```

The application will open in your default web browser at `http://localhost:8501`.

## Running Tests

To run the unit tests:

```bash
python -m unittest discover tests
```

## Deployment to AWS Lambda

This application can be deployed to AWS Lambda using the Serverless Framework. Detailed deployment instructions will be provided in a separate deployment guide.

## API Credits

This application uses the [Open-Meteo API](https://open-meteo.com/) for weather data. No API key is required.

## License

This project is open source and available under the MIT License.