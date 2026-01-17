import sqlite3
import pandas as pd

conn = sqlite3.connect("library.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    book_id INTEGER PRIMARY KEY,
    title TEXT,
    author TEXT,
    total_copies INTEGER
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS borrowed_books (
    borrow_id INTEGER PRIMARY KEY,
    book_id INTEGER,
    borrower_name TEXT,
    borrow_date TEXT,
    return_date TEXT
)
""")
conn.commit()

cursor.execute("INSERT OR IGNORE INTO books VALUES (1,'Python Basics','John',5)")
cursor.execute("INSERT OR IGNORE INTO books VALUES (2,'Data Science','Alice',3)")
cursor.execute("INSERT OR IGNORE INTO books VALUES (3,'ML Intro','Bob',4)")

cursor.execute("""
INSERT OR IGNORE INTO borrowed_books
VALUES (1,1,'Ezekiel','2025-12-01','2025-12-10')
""")
conn.commit()

df = pd.read_csv("new_books.csv")
df = df.dropna()
cursor.execute("DELETE FROM books")
conn.commit()
df.to_sql("books", conn, if_exists="append", index=False)

print("\nAll Books:")
for row in cursor.execute("SELECT * FROM books"):
    print(row)

print("\nOverdue Books:")
for row in cursor.execute("""
SELECT * FROM borrowed_books
WHERE return_date < DATE('now')
"""):
    print(row)

print("\nPopular Books:")
for row in cursor.execute("""
SELECT book_id, COUNT(*) FROM borrowed_books
GROUP BY book_id
ORDER BY COUNT(*) DESC
"""):
    print(row)

print("\nBorrow Details:")
for row in cursor.execute("""
SELECT b.title, bb.borrower_name
FROM books b
JOIN borrowed_books bb
ON b.book_id = bb.book_id
"""):
    print(row)

conn.close()