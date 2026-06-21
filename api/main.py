from fastapi import FastAPI
import sqlite3

app = FastAPI()

@app.get("/books")
def get_books():
    conn = sqlite3.connect("data/books.db")
    cursor = conn.cursor()

    cursor.execute("SELECT title, price, url FROM books")
    rows = cursor.fetchall()

    return [
        {"title": r[0], "price": r[1], "url": r[2]}
        for r in rows
    ]