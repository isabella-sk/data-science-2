import pandas as pd
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from currency_converter import CurrencyConverter

df = pd.read_csv("1-extraction-data/books_scraped.csv")

# Supprimer le symbole £ mal encodé
df["price"] = df["price"].str.replace("Â£", "", regex=False)

df["price"] = df["price"].astype(float)

# Conversion devise £ -> €
c = CurrencyConverter()
df["price"] = df["price"].apply(lambda x: c.convert(x, "GBP", "EUR"))
df["price"] = df["price"].apply(lambda x: round(x, 2))
df["availability"] = df["availability"].str.contains("In stock")

descriptions = []
covers = []
stocks = []
notes = []

base_url = "https://books.toscrape.com/catalogue/"

rating_map = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

for url in df["url"]:
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    # Description
    desc = soup.find("meta", {"name": "description"})
    descriptions.append(desc["content"].strip() if desc else "")

    # Couverture
    img = soup.find("div", class_="item active").img
    covers.append(urljoin(base_url, img["src"]) if img else "")

    # Stock
    stock_text = soup.find("p", class_="instock availability").text.strip()
    stocks.append(stock_text)

    # Note
    rating_tag = soup.find("p", class_="star-rating")
    rating_class = rating_tag["class"][1] if rating_tag else None
    notes.append(rating_map.get(rating_class, 0))

df["description"] = descriptions
df["description"] = df["description"].str[:150].str.strip() + "..."
df["cover"] = covers
df["stock"] = stocks
df["rating"] = notes

df.to_json(
    "books_clean.json",
    orient="records",
    force_ascii=False,
    indent=2
)

print("fichier books_clean.json généré")