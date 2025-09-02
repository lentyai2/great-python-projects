import json
from typing import Final
import requests
from model import Weather, dt

API_KEY: Final = "df5383637e1bac27ab1293ae19723f03"
BASE_URL: Final = "https://api.openweathermap.org/data/2.5/forecast"

def get_weather_city(city_name: str, mock: bool = True) -> dict:
  if mock:
    with open('dummy_data.json') as f:
      return json.load(f)
    
  # Request live data:
  payload: dict = {
      "q": city_name,
      "appid": API_KEY,
      "units": "metric"
  }
  try:
      request = requests.get(BASE_URL, params=payload)
      request.raise_for_status()  # Raise an error for HTTP errors
      return request.json()
  except requests.RequestException as e:
      print(f"Error fetching weather data: {e}")
      return {"error": str(e)}

def get_weather_details(weather: dict) -> list[Weather]:
  days: list[dict] = weather.get('list')
  if not days:
     raise Exception(f'Problem with json: {weather}')
  
  list_of_weather: list[Weather] = []
  for day in days:
      w: Weather = Weather(
         date=dt.fromtimestamp(day.get('dt')), 
         details=(details:= day.get('main')), 
         temp=(details.get('temp')),
         weather=(weather:= day.get('weather')),
         description=(weather[0].get('description'))
      )
      list_of_weather.append(w)
  return list_of_weather
