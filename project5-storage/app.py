from flask import Flask
import os

app = Flask(__name__)
FILE_PATH = "/app/data/counter.txt"

@app.route("/")
def home():
    if not os.path.exists(FILE_PATH):
        with open(FILE_PATH, "w") as f:
            f.write("1")
        return "Counter initialized to 1"

    with open(FILE_PATH, "r+") as f:
        count = int(f.read().strip())
        count += 1
        f.seek(0)
        f.write(str(count))
        f.truncate()

    return f"Counter value: {count}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
