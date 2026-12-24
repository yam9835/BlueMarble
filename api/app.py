from flask import Flask, jsonify
import redis
import os

app = Flask(__name__)

redis_client = redis.Redis(
    host=os.getenv("REDIS_HOST", "bluemarble-redis"),
    port=6379,
    password=os.getenv("REDIS_PASSWORD"),
    decode_responses=True,
    socket_connect_timeout=2,
    socket_timeout=2
)

@app.route("/health")
def health():
    return jsonify(status="healthy"), 200

@app.route("/ready")
def ready():
    try:
        redis_client.ping()
        return jsonify(status="ready"), 200
    except redis.RedisError:
        return jsonify(status="not ready"), 503

@app.route("/api/visits")
def visits():
    try:
        count = redis_client.incr("visits")

        return jsonify(
            message=os.getenv("WELCOME_MESSAGE", "Welcome to Bluemarble"),
            version=os.getenv("APP_VERSION", "v1"),
            visits=count,
            pod=os.getenv("POD_NAME", "unknown")
        )

    except redis.RedisError:
        return jsonify(error="Redis unavailable"), 503

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)