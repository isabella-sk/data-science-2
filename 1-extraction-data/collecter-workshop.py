import requests
from bs4 import BeautifulSoup
import pandas as pd
from urllib.parse import urljoin
import time

base_url = "https://books.toscrape.com/catalogue/"
books_data = []

# Configuration de la session avec headers
session = requests.Session()
session.headers.update({
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
})

for count in range(1, 51):
    page_url = f"https://books.toscrape.com/catalogue/page-{count}.html"
    
    try:
        response = session.get(page_url, timeout=10)
        soup = BeautifulSoup(response.text, "html.parser")
        
        for book in soup.select('article.product_pod'):

            relative_link = book.select('h3 > a')[0]['href']
            book_url = urljoin(base_url, relative_link)
            
            try:
                # Pause entre les requêtes pour éviter la surcharge
                time.sleep(0.5)
                
                book_resp = session.get(book_url, timeout=10)
                book_soup = BeautifulSoup(book_resp.text, "html.parser")
                
                title = book_soup.find('h1').text
                
                price_text = book_soup.find("p", class_="price_color").text
                price_clean = price_text.replace('Â£', '').replace('Ã‚', '').strip()
                price_float = float(price_clean)
                price_float = float(price_clean)
                price_formatted = f"{round(price_float, 2):.2f} Â£"
                
                availability = book_soup.find("p", class_="instock availability").text.strip()
                category = book_soup.find("ul", class_="breadcrumb").find_all("li")[2].a.text
                
                books_data.append({
                    "title": title,
                    "price": price_formatted,
                    "availability": availability,
                    "category": category,
                    "url": book_url
                })
                
                print(f"{len(books_data)}: {title}")
                
            except Exception as e:
                print(f"Erreur sur {book_url}: {e}")
                continue
        
        print(f"Page {count}/50 terminée")
        
    except Exception as e:
        print(f"Erreur sur la page {count}: {e}")
        continue

df = pd.DataFrame(books_data)
print(f"\nRésultat scraping, {len(books_data)} livres extraits !")
print("Fichier 'books_scraped.csv' créé !")
df.to_csv('1-extraction-data/books_scraped.csv', index=False)