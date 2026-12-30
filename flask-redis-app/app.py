from flask import Flask
import redis
import time
import os

app = Flask(__name__)

REDIS_HOST = os.getenv("REDIS_HOST", "redis")
REDIS_PORT = int(os.getenv("REDIS_PORT", "6379"))

r = None

while r is None:
    try:
        r = redis.Redis(
            host=REDIS_HOST,
            port=REDIS_PORT,
            decode_responses=True
        )
        r.ping()
    except Exception:
        print("Waiting for Redis...")
        r = None
        time.sleep(2)


@app.route("/")
def home():
    count = r.incr("visits")
    return f"Hello! This page has been visited {count} times."


app.run(host="0.0.0.0", port=5000)
