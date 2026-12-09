import sqlite3
import requests

conn = sqlite3.connect("books.db")
c = conn.cursor()
c.execute('''CREATE TABLE IF NOT EXISTS books(
              id INTEGER PRIMARY KEY AUTOINCREMENT,
              title TEXT NOT NULL,
              author TEXT,
              year INTEGER,
              UNIQUE(title, author)
              )
              ''')
try:
    response = requests.get("https://openlibrary.org/search.json?q=python&limit=20",timeout=10)
    response.raise_for_status()
    book = response.json()
except requests.RequestException:
    print("Error fetching data from Open Library API")
    raise SystemExit(1)

for item in book["docs"]:
    title = item.get("title", "Unknown")
    authors = item.get("author_name", [])
    year = item.get("first_publish_year")
    if authors:
        author = authors[0]
    else:
        author = "Unknown"
    c.execute("INSERT OR IGNORE INTO books (title, author, year) VALUES (?, ?, ?)", (title, author, year))
conn.commit()
c.execute("SELECT title, author, year FROM books")
for row in c.fetchall():
    print(row)
    c.execute("SELECT COUNT(*) FROM books")
print(c.fetchone()[0])
conn.close()