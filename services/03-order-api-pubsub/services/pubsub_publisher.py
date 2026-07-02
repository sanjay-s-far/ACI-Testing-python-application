import json
import logging

from google.cloud import pubsub_v1

from config import Config

logger = logging.getLogger(__name__)


class PubSubPublisher:
    def __init__(self):
        self.config = Config()
        self._publisher = None

    def _get_publisher(self):
        if self._publisher is None:
            self._publisher = pubsub_v1.PublisherClient()
        return self._publisher

    def publish_order(self, order_data: dict) -> str:
        payload = json.dumps(order_data).encode("utf-8")

        if not self.config.GCP_PROJECT_ID:
            message_id = f"mock-{hash(payload)}"
            logger.info("Mock published order %s", order_data.get("order_id", "unknown"))
            return message_id

        publisher = self._get_publisher()
        topic_path = publisher.topic_path(self.config.GCP_PROJECT_ID, self.config.PUBSUB_TOPIC)
        future = publisher.publish(
            topic_path,
            data=payload,
            content_type="application/json",
            order_id=str(order_data.get("order_id", "")),
        )
        message_id = future.result()
        logger.info("Published order %s as message %s", order_data.get("order_id"), message_id)
        return message_id
