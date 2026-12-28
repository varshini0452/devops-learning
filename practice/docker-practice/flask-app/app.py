import os

import redis
from flask import Flask

app = Flask(__name__)

redis_client = redis.Redis(
    host=os.getenv("REDIS_HOST", "redis"),
    port=int(os.getenv("REDIS_PORT", "6379")),
    decode_responses=True
)

@app.route("/")
def home():
    return "Hello! My Flask application is running."

@app.route("/about")
def about():
    return "This is my Docker Compose Flask application."

@app.route("/health")
def health():
    return {"status": "healthy"}

@app.route("/count")
def count():
    visits = redis_client.incr("visits")
    return {"visits": visits}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
