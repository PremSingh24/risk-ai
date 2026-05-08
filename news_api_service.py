import requests
import os
from dotenv import load_dotenv

load_dotenv()


class NewsAPIService:

    def __init__(self):

        self.api_key = os.getenv("NEWS_API_KEY")

    def fetch_supplier_news(self, query):

        url = "https://newsapi.org/v2/everything"

        params = {
            "q": query,
            "language": "en",
            "sortBy": "publishedAt",
            "pageSize": 10,
            "apiKey": self.api_key
        }

        response = requests.get(url, params=params)

        if response.status_code == 200:
            return response.json().get("articles", [])

        return []