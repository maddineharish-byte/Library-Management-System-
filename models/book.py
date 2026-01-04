from database.db import get_connection

class Book:
    def add_book(self, title, author, quantity):
        conn = get_connection()
        cur = conn.cursor()

        cur.execute(
            "INSERT INTO books (title, author, quantity) VALUES (?, ?, ?)",
            (title, author, quantity)
        )

        conn.commit()
        conn.close()

    def view_books(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM books")
        return cur.fetchall()
