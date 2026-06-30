import sqlite3


DB_NAME = "database/memory.db"


def init_db():

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS conversations(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        customer_name TEXT,
        query TEXT,
        response TEXT
    )
    """)

    conn.commit()
    conn.close()


def save_conversation(customer_name, query, response):

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO conversations
        (customer_name, query, response)
        VALUES (?, ?, ?)
        """,
        (customer_name, query, response)
    )

    conn.commit()
    conn.close()



def get_last_issue(customer_name):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT query
        FROM conversations
        WHERE customer_name = ?
          AND LOWER(query) NOT LIKE '%previous support issue%'
        ORDER BY id DESC
        LIMIT 1
        """,
        (customer_name,),
    )

    row = cursor.fetchone()

    conn.close()

    if row:
        return row[0]

    return "No previous issue found."
