from database.db import get_connection
from datetime import date

class Transaction:
    def issue_book(self, book_id, member_id):
        conn = get_connection()
        cur = conn.cursor()

        cur.execute(
            "INSERT INTO transactions VALUES (?, ?, ?, ?, ?)",
            (book_id, member_id, str(date.today()), None, 0)
        )

        cur.execute(
            "UPDATE books SET quantity = quantity - 1 WHERE id = ?",
            (book_id,)
        )

        conn.commit()
        conn.close()

    def return_book(self, book_id):
        conn = get_connection()
        cur = conn.cursor()

        cur.execute(
            "UPDATE transactions SET return_date = ?, fine = ? WHERE book_id = ? AND return_date IS NULL",
            (str(date.today()), 0, book_id)
        )

        cur.execute(
            "UPDATE books SET quantity = quantity + 1 WHERE id = ?",
            (book_id,)
        )

        conn.commit()
        conn.close()
