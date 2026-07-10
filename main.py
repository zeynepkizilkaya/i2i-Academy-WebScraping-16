from scraper import scrape_books

books = scrape_books()

for book in books:
    print(book)