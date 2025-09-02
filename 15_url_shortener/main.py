from typing import Final
import requests

API_KEY: Final[str] = "YOUR_API_KEY"
BASE_URL: Final[str] = "https://cutt.ly/api/api.php"


def shorten_url(long_url: str) -> str:
  payload: dict = {'key': API_KEY, 'short': long_url}
  request = requests.get(BASE_URL, params=payload)
  data: dict = request.json()

  if url_data := data.get('url'):
    if url_data.get('status') == 7:
      short_link: str = url_data.get('shortLink')
      print('Link:', short_link)
    else:
      print('Error:', url_data.get('message'))

def main():
  input_link: str = input("Enter a URL to shorten: ")
  shorten_url(input_link)

if __name__ == "__main__":
  main()
