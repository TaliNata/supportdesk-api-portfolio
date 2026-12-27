import sqlite3

DATABASE_NAME = "supportdesk.db"


def get_connection():
    connection = sqlite3.connect(DATABASE_NAME)
    connection.row_factory = sqlite3.Row
    return connection


def create_table():
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT NOT NULL,
            priority TEXT NOT NULL
        )
    """)

    columns = connection.execute("PRAGMA table_info(tickets)").fetchall()

    column_names = [column["name"] for column in columns]

    if "owner" not in column_names:
        connection.execute("""
            ALTER TABLE tickets
            ADD COLUMN owner TEXT NOT NULL DEFAULT 'admin'
        """)

    connection.commit()
    connection.close()
