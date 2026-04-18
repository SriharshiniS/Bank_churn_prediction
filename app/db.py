import sqlite3
from datetime import datetime
from config import BASE_DIR

DB_PATH = BASE_DIR / "churn.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS predictions (
        id INTEGER PRIMARY KEY,
        credit REAL,
        age REAL,
        tenure REAL,
        balance REAL,
        products REAL,
        active REAL,
        prediction INTEGER,
        time TEXT
    )
    """)

    conn.commit()
    conn.close()


def insert_prediction(data, prediction):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    c.execute("""
    INSERT INTO predictions VALUES (NULL,?,?,?,?,?,?,?,?)
    """, (
        data["CreditScore"],
        data["Age"],
        data["Tenure"],
        data["Balance"],
        data["NumOfProducts"],
        data["IsActiveMember"],
        prediction,
        str(datetime.now())
    ))

    conn.commit()
    conn.close()