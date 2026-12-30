from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello from Docker Flask!"

@app.route("/about")
def about():
    return "Docker is awesome!"

app.run(host="0.0.0.0", port=5000)
