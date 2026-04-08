import requests
from bs4 import BeautifulSoup

class SimpleScraper:
    def scrape_titles(self, url):
        response = requests.get(url)
        soup = BeautifulSoup(response.text, "html.parser")

        titles = soup.find_all("h2")

        for i, title in enumerate(titles):
            print(f"{i+1}. {title.text.strip()}")