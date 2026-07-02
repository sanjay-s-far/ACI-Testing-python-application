import logging
import os

from django.conf import settings

logger = logging.getLogger(__name__)


class PubSubPublisher:
    def __init__(self):
        self.project_id = settings.GCP_PROJECT_ID
        self.topic_name = settings.PUBSUB_TOPIC
        self._publisher = None

    def _get_publisher(self):
        if self._publisher is None:
            from google.cloud import pubsub_v1

            self._publisher = pubsub_v1.PublisherClient()
        return self._publisher

    def publish_xml(self, xml_payload: bytes, attributes: dict | None = None) -> str:
        if not self.project_id:
            logger.warning("GCP_PROJECT_ID not set; running in mock publish mode")
            message_id = f"mock-{hash(xml_payload)}"
            logger.info("Mock published message %s (%d bytes)", message_id, len(xml_payload))
            return message_id

        publisher = self._get_publisher()
        topic_path = publisher.topic_path(self.project_id, self.topic_name)
        future = publisher.publish(
            topic_path,
            data=xml_payload,
            content_type="application/xml",
            **(attributes or {}),
        )
        message_id = future.result()
        logger.info("Published message %s to topic %s", message_id, self.topic_name)
        return message_id
