import logging

from google.cloud import pubsub_v1

from config import Config
from services.ibmmq_publisher import IBMMQPublisher
from services.xml_validator import validate_order_xml

logger = logging.getLogger(__name__)


class PubSubConsumer:
    def __init__(self):
        self.config = Config()
        self.mq_publisher = IBMMQPublisher()
        self._subscriber = None

    def _get_subscriber(self):
        if self._subscriber is None:
            self._subscriber = pubsub_v1.SubscriberClient()
        return self._subscriber

    def _callback(self, message):
        xml_payload = message.data
        logger.info("Received Pub/Sub message %s (%d bytes)", message.message_id, len(xml_payload))

        if not validate_order_xml(xml_payload):
            logger.error("Invalid XML in message %s; nacking", message.message_id)
            message.nack()
            return

        try:
            self.mq_publisher.publish(xml_payload)
            message.ack()
            logger.info("Forwarded message %s to IBM MQ", message.message_id)
        except Exception:
            logger.exception("Failed to forward message %s to IBM MQ", message.message_id)
            message.nack()

    def start(self):
        if not self.config.GCP_PROJECT_ID:
            logger.warning("GCP_PROJECT_ID not set; consumer cannot start without it")
            return

        subscriber = self._get_subscriber()
        subscription_path = subscriber.subscription_path(
            self.config.GCP_PROJECT_ID,
            self.config.PUBSUB_SUBSCRIPTION,
        )
        logger.info("Listening on subscription %s", subscription_path)
        streaming_pull_future = subscriber.subscribe(subscription_path, callback=self._callback)

        try:
            streaming_pull_future.result()
        except KeyboardInterrupt:
            streaming_pull_future.cancel()
            streaming_pull_future.result()
