import sqlite3


def init_db(logger):
    """
    Initialize SQLite database.
    """

    conn = sqlite3.connect("data/books.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        price REAL,
        url TEXT
    )
    """)

    conn.commit()
    logger.info("Database initialized")
    return conn


def insert_book(conn, book, logger):
    """
    Insert single book into database.
    """

    try:
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO books (title, price, url) VALUES (?, ?, ?)",
            (book["title"], book["price"], book["url"])
        )

        conn.commit()
        logger.info(f"Inserted book: {book['title']}")

    except Exception as e:
        logger.error(f"DB insert error: {str(e)}")