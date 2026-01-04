from database.db import get_connection

class Member:
    def add_member(self, name, email):
        conn = get_connection()
        cur = conn.cursor()

        cur.execute(
            "INSERT INTO members (name, email) VALUES (?, ?)",
            (name, email)
        )

        conn.commit()
        conn.close()

    def view_members(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM members")
        return cur.fetchall()
