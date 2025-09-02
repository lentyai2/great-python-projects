from weather_api import get_weather_city, get_weather_details, Weather

def main():
  user_city: str = input('Enter a city: ')

  # Get curr weather details
  current_weather: dict = get_weather_city(user_city, mock=False)
  weather_details: list[Weather] = get_weather_details(current_weather)

  # Curr days
  dfmt: str = '%Y-%m-%d'
  days: list[str] = sorted(list({f'{data.date:dfmt}' for data in weather_details}))

  for day in days:
      print(day)
      print('---')

  grouped: list[Weather] = [current for current in weather_details if f'{current.date:dfmt}' == day]

  for element in grouped:
      print(element)
  print('====================')


if __name__ == "__main__":
    main()