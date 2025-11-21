import requests
from bs4 import BeautifulSoup
import schedule
import time
import csv
from datetime import datetime

URL = "https://www.w3schools.com/python/"

def scrape_data():
    print("Scraping Started...")

    response = requests.get(URL)
    soup = BeautifulSoup(response.text, "html.parser")
    links = soup.find_all("a")

    data = []

    for a in links:
        text = a.get_text(strip=True)
        if text:
            data.append([datetime.now().strftime("%Y-%m-%d %H:%M:%S"), text])
    with open("scraped_data.csv", "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerows(data)

    print(f"Scraped {len(data)} items and saved to CSV.\n")
scrape_data()
schedule.every(1).minutes.do(scrape_data)

print("Scheduler started...")

while True:
    schedule.run_pending()
    time.sleep(1)
