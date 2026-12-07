Question:
CSV Data Import to a Database: Write a Python script that reads data from a CSV file containing user information (e.g., name, email) and inserts it into a SQLite database.

To run this file, use:

``python csv_import.py``

Working:

- The CSV has a header row with the columns name and email. 
- Email must be unique, since it identifies a user. Re-running the script won't create duplicates (INSERT OR IGNORE).
- Rows with a blank name, or an email that doesn't look valid (a simple check: one @ with a dot in the domain), are skipped and reported with their line number.
- Header names and values are trimmed of whitespace, and emails are stored in lowercase so A@x.com and a@x.com count as the same user.
- The file is UTF-8 (utf-8-sig also handles the BOM that Excel adds). The database is users.db.
- Only the standard library is used, so no installs are needed.
- The CSV path can be passed as an argument and defaults to users.csv