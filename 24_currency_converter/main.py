import json
from typing import Final
from urllib import response # For constants
import requests

BASE_URL: Final[str] = "https://api.exchangerate-api.com/v4/latest/"
API_KEY: Final[str] = "YOUR_API_KEY"

def get_rates(mock: bool = False) -> dict:
  if mock:
    try: 
      with open('rates.json', 'r', encoding='utf-8') as file:
        return json.load(file)  # Return mock data for testing
    except FileNotFoundError:
      return {"error": "Mock data not found"}
    except json.JSONDecodeError:
      return {"error": "Error decoding JSON"}

  # payload: dict = {'access_key': API_KEY}
  request = requests.get(url=BASE_URL)
  data: dict = request.json()

  # with open('rates.json', 'w') as file:
  #   json.dump(data, file)

  return data

def get_currency(currency: str, rates: dict) -> float:
  currency: str = currency.upper()
  if currency in rates.keys():
    return rates.get(currency)
  else:
    raise ValueError(f"Currency '{currency}' not found.")
  

def convert_curency(amount: float, base: str, vs: str, rates: dict) -> float:
  base_rate: float = get_currency(base, rates)
  vs_rate: float = get_currency(vs, rates)

  conversion: float = round((vs_rate / base_rate) * amount, 2)
  print(f'{amount:,.2f} ({base}) is: {conversion:,.2f} ({vs})')
  return conversion

def main():
  data: dict = get_rates(mock=True)
  rates: dict = data.get("rates")
  
  convert_curency(100, 'USD', 'EUR', rates)

if __name__ == "__main__":
  main()