# weather-provider-fastapi
Weather API

A RESTful Weather API developed with Python and FastAPI, integrating multiple weather data providers to retrieve real-time weather information.

Features

- Integration with OpenWeather and Open-Meteo APIs.
- Asynchronous HTTP requests using HTTPX.
- FastAPI-based REST endpoints.
- Standardized JSON responses across different providers.
- Response validation using Pydantic.
- Geographic coordinate validation (Latitude and Longitude).
- Error handling for external API requests.
- Interactive API documentation with Swagger UI.

Technologies Used

- Python
- FastAPI
- HTTPX
- Pydantic
- python-dotenv

API Endpoints

Method| Endpoint| Description
GET| "/Weather/openweather"| Retrieves weather data from OpenWeather
GET| "/Weather/openmeteo"| Retrieves weather data from Open-Meteo

Both endpoints accept latitude and longitude as query parameters and return standardized JSON responses containing:

- Provider
- Temperature
- Humidity
- Wind Speed

Running the Project

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install dependencies:
   pip install -r requirements.txt
4. Configure the required environment variables in a ".env" file.
5. Start the FastAPI server:
   uvicorn main:app --reload
6. Open the interactive API documentation:
   "http://127.0.0.1:8000/docs"

Project Goal

This project demonstrates the development of an asynchronous REST API with multiple external data providers, standardized response structures, input validation, and error handling.

