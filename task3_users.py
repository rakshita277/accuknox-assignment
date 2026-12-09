import csv
import sqlite3

conn = sqlite3.connect("users.db")
c = conn.cursor()
c.execute('''CREATE TABLE IF NOT EXISTS users(
              id INTEGER PRIMARY KEY AUTOINCREMENT,
              name TEXT NOT NULL,
              email TEXT NOT NULL,
              UNIQUE(email)
              )
              ''')
try:
    with open("users.csv", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            name = row["name"]
            email = row["email"]
            if "@" not in email:
                print(f"Invalid email address: {email}")
                continue
            c.execute("INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)", (name, email))
except FileNotFoundError:
    print("users.csv file not found.")
    raise SystemExit(1)
conn.commit()
c.execute("SELECT name, email FROM users")
for row in c.fetchall():
    print(row)
conn.close()