from flask import Flask
import os
import psycopg2

app = Flask(__name__)

@app.route("/")
def hello():
    return "Hello from Docker + Postgres!"

@app.route("/db")
def db():
    conn = psycopg2.connect(
        host=os.environ.get("DB_HOST"),
        database=os.environ.get("DB_NAME"),
        user=os.environ.get("DB_USER"),
        password=os.environ.get("DB_PASSWORD")
    )
    cur = conn.cursor()
    cur.execute("SELECT version();")
    version = cur.fetchone()
    cur.close()
    conn.close()
    return f"PostgreSQL version: {version}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
