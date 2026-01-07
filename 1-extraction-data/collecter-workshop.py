import requests
from bs4 import BeautifulSoup
import pandas as pd
from urllib.parse import urljoin

base_url = "https://books.toscrape.com/catalogue/"
books_data = []

for count in range(1, 11):
    page_url = f"https://books.toscrape.com/catalogue/page-{count}.html"
    response = requests.get(page_url)
    soup = BeautifulSoup(response.text, "html.parser")
    
    for book in soup.select('article.product_pod'):

        relative_link = book.select('h3 > a')[0]['href']
        book_url = urljoin(base_url, relative_link)
        
        book_resp = requests.get(book_url)
        book_soup = BeautifulSoup(book_resp.text, "html.parser")
        
        title = book_soup.find('h1').text
        
        price_text = book_soup.find("p", class_="price_color").text
        price_clean = price_text.replace('£', '').replace('Â', '').strip()
        price_float = float(price_clean)
        price_float = float(price_clean)
        price_formatted = f"{round(price_float, 2):.2f} £"
        
        availability = book_soup.find("p", class_="instock availability").text.strip()
        category = book_soup.find("ul", class_="breadcrumb").find_all("li")[2].a.text
        
        books_data.append({
            "title": title,
            "price": price_formatted,
            "availability": availability,
            "category": category,
            "url": book_url
        })

df = pd.DataFrame(books_data)
print("Résultat scraping, fichier 'books_scraped_1.csv' créé !")
df.to_csv('1-extraction-data/books_scraped.csv', index=False)