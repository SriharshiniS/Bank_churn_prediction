import sqlite3

def get_stats():

    conn = sqlite3.connect("churn.db")
    c = conn.cursor()

    c.execute("SELECT prediction FROM predictions")
    rows = c.fetchall()

    safe = len([r for r in rows if r[0] == 0])
    churn = len([r for r in rows if r[0] == 1])

    conn.close()

    return {
        "safe": safe,
        "churn": churn
    }