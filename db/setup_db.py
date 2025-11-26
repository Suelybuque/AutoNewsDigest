import sqlite3
from config import DB_PATH

#connect to SQLite db
conn = sqlite3.connect(DB_PATH)
cursor= conn.cursor()

#Create a table for storing articles

cursor.execute("""
    CREATE TABLE IF NOT EXISTS articles(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        source TEXT,
        author TEXT,
        title TEXT,
        description TEXT,
        content TEXT,
        url TEXT UNIQUE,
        publishedAt TEXT,
        category TEXT,
        sentiment TEXT,
        summary TEXT
    )
""")

conn.commit()
conn.close()

print(f"Database created, table articles is ready at {DB_PATH}")