from flask import Flask, request, jsonify
import redis
import os

app = Flask(__name__)

# Connect Flask to Redis
redis_client = redis.Redis(
    host=os.getenv("REDIS_HOST", "localhost"),
    port=6379,
    decode_responses=True
)


@app.route("/")
def home():
    return "Welcome to Kubernetes Redis Application!"


@app.route("/health")
def health():
    try:
        redis_client.ping()
        return jsonify({
            "status": "healthy",
            "redis": "connected"
        })
    except redis.RedisError:
        return jsonify({
            "status": "unhealthy",
            "redis": "disconnected"
        }), 503


# Store student messages
@app.route("/messages", methods=["POST"])
def add_message():

    data = request.get_json()

    if not data or not data.get("message"):
        return jsonify({
            "error": "Message is required"
        }), 400

    message = data["message"]

    redis_client.rpush("student_messages", message)

    return jsonify({
        "status": "success",
        "message": message
    }), 201


# Retrieve student messages
@app.route("/messages", methods=["GET"])
def get_messages():

    messages = redis_client.lrange(
        "student_messages", 0, -1
    )

    return jsonify({
        "total_messages": len(messages),
        "messages": messages
    })


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )