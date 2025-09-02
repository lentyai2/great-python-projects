from selenium import webdriver
from selenium.webdriver.chrome.service import Service

class Browser:
    def __init__(self, driver_path: str):
        print('Starting up')
        self.service = Service(executable_path=driver_path)
        self.browser = webdriver.Chrome(service=self.service)


    def open_url(self, url: str):
        print(f'Opening: {url}')
        self.browser.get(url)

    def close(self):
        print('Closing browser...')
        self.browser.close() # .quit() to close all WebDriver sessions

if __name__ == "__main__":
    browser = Browser(driver_path="path/to/chromedriver")
    browser.open_url("https://www.example.com")
    browser.close()