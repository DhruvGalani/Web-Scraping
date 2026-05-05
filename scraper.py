# PROJECT : Web Scraping + Sentiment Analysis
# Author: Dhruv Galani | TU Chemnitz
# Practice site: books.toscrape.com (free + legal)

import requests
from bs4 import BeautifulSoup
import pandas as pd
import time, random

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)',
    'Accept-Language': 'en-US,en;q=0.9',
}

def scrape_books(max_pages=5):
    """Scrape books.toscrape.com — safe practice site"""
    all_books = []
    
    for page in range(1, max_pages + 1):
        url = f"http://books.toscrape.com/catalogue/page-{page}.html"
        response = requests.get(url, headers=HEADERS)
        soup = BeautifulSoup(response.content, 'html.parser')
        books = soup.find_all('article', class_='product_pod')
        
        for book in books:
            title  = book.h3.a['title']
            price  = book.find('p', class_='price_color').text
            rating = book.p['class'][1]  # One, Two, Three, Four, Five
            avail  = book.find('p', class_='availability').text.strip()
            all_books.append({
                'title': title, 'price': price,
                'rating': rating, 'availability': avail
            })
        
        print(f"Page {page}: {len(books)} books")
        time.sleep(random.uniform(1, 2))
    
    df = pd.DataFrame(all_books)
    df.to_csv('scraped_books.csv', index=False)
    print(f"Done! {len(df)} books saved.")
    return df

df = scrape_books()
print(df.head())