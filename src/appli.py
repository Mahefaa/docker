from flask import Flask
import psycopg2, os

app = Flask(__name__)

@app.route("/")
def hello():
    conn = psycopg2.connect(
        host=os.getenv("DB_HOST", "localhost"),
        database=os.getenv("POSTGRES_DB"),
        user=os.getenv("POSTGRES_USER"),
        password=os.getenv("POSTGRES_PASSWORD")
        // inject env from docker secrets not .env
    )
    cur = conn.cursor()
    cur.execute("SELECT NOW();")
    result = cur.fetchone()
    cur.close()
    conn.close()
    return f"Hello from Flask! Database time: {result[0]}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
