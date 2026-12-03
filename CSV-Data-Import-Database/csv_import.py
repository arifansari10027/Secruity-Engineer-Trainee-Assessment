import csv
import re
import sqlite3
import sys

DB_NAME = "user.db"
DEFAULT_CSV = "user.csv"
EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def init_db(conn):
    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id    INTEGER PRIMARY KEY AUTOINCREMENT,
            name  TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
        )
    """)


def read_csv(path):
    """Read and validate rows. Returns (valid_rows, list_of_error_messages)."""
    valid, errors = [], []
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        reader.fieldnames = [h.strip().lower() for h in reader.fieldnames or []]
        if not {"name", "email"} <= set(reader.fieldnames):
            raise ValueError("CSV must have 'name' and 'email' columns.")

        for line_no, row in enumerate(reader, start=2):  
            name = (row.get("name") or "").strip()
            email = (row.get("email") or "").strip().lower()
            if not name:
                errors.append(f"Line {line_no}: missing name")
            elif not EMAIL_PATTERN.match(email):
                errors.append(f"Line {line_no}: invalid email '{email}'")
            else:
                valid.append((name, email))
    return valid, errors


def insert_users(conn, users):
    """Insert users, skipping duplicate emails. Returns count of new rows."""
    before = conn.total_changes
    conn.executemany("INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)", users)
    conn.commit()
    return conn.total_changes - before


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_CSV
    try:
        users, errors = read_csv(path)
    except FileNotFoundError:
        sys.exit(f"File not found: {path}")
    except ValueError as err:
        sys.exit(str(err))

    with sqlite3.connect(DB_NAME) as conn:
        init_db(conn)
        added = insert_users(conn, users)
        total = conn.execute("SELECT COUNT(*) FROM users").fetchone()[0]

    print(f"Valid rows: {len(users)} | New inserted: {added} | "
          f"Duplicates ignored: {len(users) - added} | Rejected: {len(errors)}")
    for msg in errors:
        print("  -", msg)
    print(f"Total users in database: {total}")


if __name__ == "__main__":
    main()