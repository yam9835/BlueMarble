from flask import Flask, jsonify, request
import redis
import os
import hmac
import logging

app = Flask(__name__)

# Configure application logging
logging.basicConfig(
    level=os.getenv("LOG_LEVEL", "INFO").upper()
)

# Redis connection
redis_client = redis.Redis(
    host=os.getenv("REDIS_HOST", "bluemarble-redis"),
    port=6379,
    password=os.getenv("REDIS_PASSWORD"),
    decode_responses=True,
    socket_connect_timeout=2,
    socket_timeout=2
)


# Read a Kubernetes-mounted configuration file
def read_config_file(path):
    with open(path, "r", encoding="utf-8") as file:
        return file.read().strip()


# API health check
@app.route("/health", methods=["GET"])
def health():
    return jsonify(status="healthy"), 200


# API readiness check
@app.route("/ready", methods=["GET"])
def ready():
    try:
        redis_client.ping()

        return jsonify(status="ready"), 200

    except redis.RedisError:
        return jsonify(status="not ready"), 503


# Visitor counter stored in Redis
@app.route("/api/visits", methods=["GET"])
def visits():
    try:
        count = redis_client.incr("visits")

        # Read welcome message from the mounted ConfigMap
        message = read_config_file(
            "/etc/bluemarble/config/WELCOME_MESSAGE"
        )

        return jsonify(
            message=message,
            version=os.getenv("APP_VERSION", "v1"),
            visits=count,
            pod=os.getenv("POD_NAME", "unknown")
        ), 200

    except redis.RedisError:
        return jsonify(
            error="Redis unavailable"
        ), 503

    except OSError:
        return jsonify(
            error="Welcome message configuration unavailable"
        ), 503


# Display current demo username and password
@app.route("/api/config", methods=["GET"])
def get_config():
    try:
        username = read_config_file(
            "/etc/bluemarble/config/APP_USERNAME"
        )

        demo_password = read_config_file(
            "/etc/bluemarble/demo-secret/login-password"
        )

        return jsonify(
            username=username,
            demoPassword=demo_password
        ), 200

    except OSError:
        return jsonify(
            error="Configuration unavailable"
        ), 503


# Demo login endpoint
@app.route("/api/login", methods=["POST"])
def login():
    data = request.get_json(silent=True) or {}

    username = data.get("username", "")
    password = data.get("password", "")

    if not isinstance(username, str) or not isinstance(password, str):
        return jsonify(
            message="Invalid login request"
        ), 400

    try:
        expected_username = read_config_file(
            "/etc/bluemarble/config/APP_USERNAME"
        )

        expected_password = read_config_file(
            "/etc/bluemarble/demo-secret/login-password"
        )

    except OSError:
        return jsonify(
            message="Login configuration unavailable"
        ), 503

    username_valid = hmac.compare_digest(
        username.encode("utf-8"),
        expected_username.encode("utf-8")
    )

    password_valid = hmac.compare_digest(
        password.encode("utf-8"),
        expected_password.encode("utf-8")
    )

    if username_valid and password_valid:
        return jsonify(
            message="Login Successful!"
        ), 200

    return jsonify(
        message="Invalid username or password"
    ), 401


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)