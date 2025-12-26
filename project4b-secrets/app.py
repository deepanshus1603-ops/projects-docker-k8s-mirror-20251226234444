from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def home():
    secret = os.environ.get("API_KEY", "no-secret-found")
    return f"Secret value: {secret}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
