import csv
import requests
from http import HTTPStatus
from fake_useragent import UserAgent

def get_websites(csv_path: str) -> list[str]:
    websites = []
    with open(csv_path, newline='', encoding='utf-8') as csvfile:
        reader = csv.reader(csvfile)
        for row in reader:
            if 'https://' not in row[1] or 'http://' in row[1]:
                websites.append(f'https://{row[1].strip("\"")}')
            else:
                websites.append(row[1].strip("\""))

  
    return websites

def get_user_agent() -> str:
    user_agent = UserAgent()
    return user_agent.chrome

def get_status_Descriptions(status_code: int) -> str:
    for value in HTTPStatus:
        if value == status_code:
            return f'({value}) {value.name}) {value.description}'
    return "Unknown Status"

def check_website(website: str, user_agent: str) -> None:
    try:
        response = requests.get(website, headers={'User-Agent': user_agent})
        print(f'Checking {website}: {get_status_Descriptions(response.status_code)}')
    except requests.RequestException as e:
        print(f'Error checking {website}: {e}')

# print(HTTPStatus.BAD_REQUEST.name)
# print(HTTPStatus.BAD_REQUEST.value)
# print(get_user_agent())

def main():
    sites: list[str] = get_websites('websites.csv')
    user_agent: str = get_user_agent()
    for s in sites:
        check_website(s, user_agent)

if __name__ == "__main__":
    main()