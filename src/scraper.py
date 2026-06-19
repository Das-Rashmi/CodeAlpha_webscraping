import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://quotes.toscrape.com/"

response = requests.get(url)

if response.status_code != 200:
    print("Failed to fetch webpage")
    exit()

soup = BeautifulSoup(response.text, "html.parser")

quotes = soup.find_all("div", class_="quote")

data = []

for quote in quotes:
    text = quote.find("span", class_="text").get_text(strip=True)

    author = quote.find(
        "small",
        class_="author"
    ).get_text(strip=True)

    tags = [
        tag.get_text(strip=True)
        for tag in quote.find_all("a", class_="tag")
    ]

    data.append({
        "Quote": text,
        "Author": author,
        "Tags": ", ".join(tags)
    })

df = pd.DataFrame(data)

df.to_csv(
    "data/quotes.csv",
    index=False,
    encoding="utf-8"
)

print(f"Successfully scraped {len(df)} quotes")
print(df.head())