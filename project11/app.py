from flask import Flask
import psycopg2
import os

app = Flask(__name__)

DB_HOST = "postgres"
DB_NAME = os.getenv("POSTGRES_DB")
DB_USER = os.getenv("POSTGRES_USER")
DB_PASSWORD = os.getenv("POSTGRES_PASSWORD")

def get_conn():
    return psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD
    )

@app.route("/")
def home():
    conn = get_conn()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS visits (
            count INT
        )
    """)

    cur.execute("SELECT count FROM visits")
    row = cur.fetchone()

    if row is None:
        count = 1
        cur.execute("INSERT INTO visits (count) VALUES (1)")
    else:
        count = row[0] + 1
        cur.execute("UPDATE visits SET count = %s", (count,))

    conn.commit()
    cur.close()
    conn.close()

    return f"Visits: {count}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
