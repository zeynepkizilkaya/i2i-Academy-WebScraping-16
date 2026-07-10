from scraper import scrape_books
from transform import transform_data
from database import create_table, insert_books

books = scrape_books()

df = transform_data(books)

create_table()

inserted = insert_books(df)

print(df)

print("\n------ ETL SUMMARY ------")
print(f"Scraped: {len(books)} books")
print(f"Transformed: {len(df)} books")
print(f"Inserted: {inserted} books")