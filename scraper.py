import requests
from bs4 import BeautifulSoup

URL = "https://books.toscrape.com/"

def scrape_books():
    response = requests.get(URL)
    soup = BeautifulSoup(response.text, "html.parser")

    books = []

    for book in soup.select("article.product_pod"):
        title = book.h3.a["title"]
        price = book.select_one(".price_color").text
        availability = book.select_one(".availability").text.strip()

        books.append({
            "title": title,
            "price": price,
            "availability": availability
        })

    return books