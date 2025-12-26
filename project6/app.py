from flask import Flask
import time

app = Flask(__name__)
healthy = True

@app.route("/")
def home():
    return "Hello from Project 6!"

@app.route("/health")
def health():
    if healthy:
        return "OK", 200
    return "NOT OK", 500

@app.route("/crash")
def crash():
    global healthy
    healthy = False          # mark app unhealthy
    time.sleep(1000)         # simulate stuck app
    return "This will never return"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
