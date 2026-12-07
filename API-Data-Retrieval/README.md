Question: API Data Retrieval and Storage: You are tasked with fetching data from an external REST API, storing it in a local SQLite database, and displaying the retrieved data. The API provides a list of books in JSON format with attributes like title, author, and publication year.

To run this file install requests module

``python -m pip install requests``

Working:
Python script that fetches book data from a REST API, stores it in a local SQLite database, and displays the stored data. The work is split into four small functions, one per step:

Fetch: 

- The script calls the Open Library Search API using the requests library. The API returns a list of books in JSON format. A timeout and HTTP status check are included, so a network failure or server error produces a clear message instead of a crash.
- Clean: From each record I keep only the title, author and first publication year. Records without a title are skipped. Where a book has several authors, they are joined into one comma-separated value.
- Store: The cleaned records are saved in a SQLite table called books (id, title, author, year). A uniqueness rule on title, author and year prevents duplicates, so running the script repeatedly does not create repeated rows. Parameterized queries keep the insert safe from SQL injection.
- Display: The script reads the books back from the database, not from the API response, and prints them as a table with the total count. This confirms the data was actually stored.

Assumptions

- No specific API was provided, so I used the public Open Library API, which needs no API key.
- The default search is the topic "python", limited to 20 books.
- A book may have several authors, so authors are stored as one text value.
- Author and year can be missing, so they are stored as empty values and shown as "Unknown" and "N/A".
- Two records with the same title, author and year are treated as the same book.
- An internet connection is needed. If the API cannot be reached, the script prints an error and leaves the database unchanged.
- Python 3.8+ and the requests library are installed.