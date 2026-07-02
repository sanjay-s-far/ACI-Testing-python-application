import logging
import threading

from flask import Flask, jsonify

from config import Config
from services.pubsub_consumer import PubSubConsumer

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)

app = Flask(__name__)
consumer = PubSubConsumer()
consumer_thread = None


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "healthy", "service": "pubsub-xml-ibmmq"})


def start_consumer():
    consumer.start()


if __name__ == "__main__":
    config = Config()
    consumer_thread = threading.Thread(target=start_consumer, daemon=True)
    consumer_thread.start()
    app.run(host="0.0.0.0", port=config.FLASK_PORT)
