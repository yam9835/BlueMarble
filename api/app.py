from flask import Flask, jsonify, request
import redis
import os
import hmac
import logging

app = Flask(__name__)

logging.basicConfig(
    level=os.getenv("LOG_LEVEL", "INFO").upper()
)

redis_client = redis.Redis(
    host=os.getenv("REDIS_HOST", "bluemarble-redis"),
    port=6379,
    password=os.getenv("REDIS_PASSWORD"),
    decode_responses=True,
    socket_connect_timeout=2,
    socket_timeout=2
)


@app.route("/health", methods=["GET"])
def health():
    return jsonify(status="healthy"), 200


@app.route("/ready", methods=["GET"])
def ready():
    try:
        redis_client.ping()
        return jsonify(status="ready"), 200
    except redis.RedisError:
        return jsonify(status="not ready"), 503


@app.route("/api/visits", methods=["GET"])
def visits():
    try:
        count = redis_client.incr("visits")

        return jsonify(
            message=os.getenv(
                "WELCOME_MESSAGE",
                "Welcome to Bluemarble"
            ),
            version=os.getenv("APP_VERSION", "v1"),
            visits=count,
            pod=os.getenv("POD_NAME", "unknown")
        ), 200

    except redis.RedisError:
        return jsonify(
            error="Redis unavailable"
        ), 503


@app.route("/api/login", methods=["POST"])
def login():
    data = request.get_json(silent=True) or {}

    username = data.get("username", "")
    password = data.get("