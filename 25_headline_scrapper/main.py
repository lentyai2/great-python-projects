from bs4 import BeautifulSoup
import requests

def get_soup(url: str = 'https://www.thegatewaypundit.com') -> BeautifulSoup:
  # Make a request
  headers: dict = {
      'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:109.0) Gecko/20100101 Firefox/114.0'}
  request = requests.get(url, headers=headers)
  html: bytes = request.content


  # Create soup
  return BeautifulSoup(html, 'html.parser')

def get_headlines(soup: BeautifulSoup) -> list[str]:
  headlines: set = set()

  for h in soup.select('h2 > a'):
    print(h.contents[0])  
    headline: str = h.contents[0].lower()
    headlines.add(headline)
  return sorted(headlines)

def check_headlines(headlines: list[str], term: str) -> None:
  term_list: list[str] = []
  term_found: int =0

  for i, headline in enumerate(headlines, start=1):
    if term.lower() in headline:    
      term_list.append(headline)
      print(f'{i}: {headline.capitalize()} <----------------- {term}')
      term_found += 1
    else:
      print(f'{i}: {headline.capitalize()}')

  print('--------------------------------')
  if term_found:
    print(f'Found {term_found} headlines with the term "{term}"')
    print('--------------------------------')

    for i, headline in enumerate(term_list, start=1):
      print(f'{i}: {headline.capitalize()}')
  else:
    print(f'No headlines found with the term "{term}"')
  print('--------------------------------')

def main():
  soup: BeautifulSoup = get_soup()
  headlines: list[str] = get_headlines(soup)

  user_input: str = "trump"

  check_headlines(headlines, user_input)


if __name__ == "__main__":
  main()

