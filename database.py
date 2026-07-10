import psycopg2

connection = psycopg2.connect(
    host="localhost",
    database="booksdb",
    user="postgres",
    password="postgres",
    port=5432
)

cursor = connection.cursor()


def create_table():
    with open("sql/create_table.sql", "r") as file:
        cursor.execute(file.read())
        connection.commit()


def insert_books(df):
    inserted = 0

    for _, row in df.iterrows():
        cursor.execute("""
            INSERT INTO books(title, price, availability, execution_time)
            VALUES (%s,%s,%s,%s)
            ON CONFLICT(title) DO NOTHING
        """,
        (
            row["title"],
            row["price"],
            row["availability"],
            row["execution_time"]
        ))

        inserted += cursor.rowcount

    connection.commit()

    return inserted