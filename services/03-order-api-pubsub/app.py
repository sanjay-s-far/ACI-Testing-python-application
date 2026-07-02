import logging

from flask import Flask, jsonify, request
from marshmallow import ValidationError

from config import Config
from schemas.order_schema import OrderSchema
from services.pubsub_publisher import PubSubPublisher

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)

app = Flask(__name__)
order_schema = OrderSchema()
publisher = PubSubPublisher()


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "healthy", "service": "order-api-pubsub"})


@app.route("/api/v1/orders", methods=["POST"])
def create_order():
    try:
        order_data = order_schema.load(request.get_json(force=True))
    except ValidationError as exc:
        return jsonify({"error": "validation_failed", "details": exc.messages}), 400

    try:
        message_id = publisher.publish_order(order_data)
        return jsonify({
            "status": "accepted",
            "order_id": order_data["order_id"],
            "message_id": message_id,
        }), 202
    except Exception as exc:
        logging.exception("Failed to publish order")
        return jsonify({"error": "publish_failed", "message": str(exc)}), 500


if __name__ == "__main__":
    config = Config()
    app.run(host="0.0.0.0", port=config.FLASK_PORT, debug=config.FLASK_DEBUG)
