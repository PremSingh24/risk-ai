import json


class DataLoader:

    def __init__(self):

        with open("data/current_suppliers.json", "r") as f:
            self.current_suppliers = json.load(f)

        with open("data/suppliers.json", "r") as f:
            self.suppliers = json.load(f)

        with open("data/inventory.json", "r") as f:
            self.inventory = json.load(f)

        with open("data/news.json", "r") as f:
            self.news = json.load(f)

        with open("data/supplier_risk_events.json", "r") as f:
            self.events = json.load(f)

        with open("data/weather_risk.json", "r") as f:
            self.weather = json.load(f)

    def get_suppliers(self):
        return self.suppliers

    def get_inventory(self):
        return self.inventory

    def get_news(self):
        return self.news

    def get_events(self):
        return self.events

    def get_weather(self):
        return self.weather
    
    def get_current_suppliers(self):
        return self.current_suppliers