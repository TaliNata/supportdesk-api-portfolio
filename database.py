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
            priority TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'open',
            owner TEXT NOT NULL DEFAULT 'admin',
            assigned_to TEXT,
            updated_at TEXT
        )
    """)

    columns = connection.execute("PRAGMA table_info(tickets)").fetchall()

    column_names = [column["name"] for column in columns]

    if "owner" not in column_names:
        connection.execute("""
            ALTER TABLE tickets
            ADD COLUMN owner TEXT NOT NULL DEFAULT 'admin'
        """)

    if "status" not in column_names:
        connection.execute("""
            ALTER TABLE tickets
            ADD COLUMN status TEXT NOT NULL DEFAULT 'open'
        """)

    if "assigned_to" not in column_names:
        connection.execute("""
            ALTER TABLE tickets
            ADD COLUMN assigned_to TEXT
        """)

    if "updated_at" not in column_names:
        connection.execute("""
            ALTER TABLE tickets
            ADD COLUMN updated_at TEXT
        """)

    connection.commit()
    connection.close()
