import sqlite3
import requests

API_URL = "https://openlibrary.org/search.json"
DB_NAME = "books.db"


def fetch_books(query="python", limit=20):
    """Fetch book data from the REST API and return a cleaned list of tuples."""
    params = {"q": query, "limit": limit, "fields": "title,author_name,first_publish_year"}
    try:
        response = requests.get(API_URL, params=params, timeout=10)
        response.raise_for_status()          # raises on 4xx/5xx
        docs = response.json().get("docs", [])
    except (requests.RequestException, ValueError) as err:
        print(f"Failed to fetch data: {err}")
        return []

    books = []
    for d in docs:
        title = d.get("title")
        if not title:                        # skip unusable records
            continue
        author = ", ".join(d.get("author_name", [])) or None
        year = d.get("first_publish_year")
        books.append((title, author, year))
    return books


def init_db(conn):
    conn.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id     INTEGER PRIMARY KEY AUTOINCREMENT,
            title  TEXT NOT NULL,
            author TEXT,
            year   INTEGER,
            UNIQUE(title, author, year)
        )
    """)


def save_books(conn, books):
    """Insert books, ignoring duplicates. Returns number of new rows."""
    before = conn.total_changes
    conn.executemany(
        "INSERT OR IGNORE INTO books (title, author, year) VALUES (?, ?, ?)",
        books,
    )
    conn.commit()
    return conn.total_changes - before


def display_books(conn):
    rows = conn.execute("SELECT id, title, author, year FROM books ORDER BY id").fetchall()
    print(f"\n{'ID':<4} {'Title':<40} {'Author':<30} {'Year'}")
    print("-" * 85)
    for id_, title, author, year in rows:
        print(f"{id_:<4} {title[:38]:<40} {(author or 'Unknown')[:28]:<30} {year or 'N/A'}")
    print(f"\nTotal books in DB: {len(rows)}")


def main():
    books = fetch_books()
    with sqlite3.connect(DB_NAME) as conn:
        init_db(conn)
        added = save_books(conn, books)
        print(f"Fetched {len(books)} books, inserted {added} new.")
        display_books(conn)


if __name__ == "__main__":
    main()