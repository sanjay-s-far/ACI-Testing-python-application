import logging

from django.conf import settings
from django.db import transaction

from scheduler.models import OrderRecord
from scheduler.services.pubsub_publisher import PubSubPublisher
from scheduler.services.xml_builder import build_order_xml

logger = logging.getLogger(__name__)


def fetch_and_publish_pending_orders():
    batch_size = settings.SCHEDULER_BATCH_SIZE
    publisher = PubSubPublisher()

    with transaction.atomic():
        records = list(
            OrderRecord.objects.filter(status="PENDING")
            .order_by("created_at")[:batch_size]
            .values(
                "order_id",
                "customer_name",
                "product_code",
                "quantity",
                "amount",
                "status",
            )
        )

        if not records:
            logger.info("No pending orders to publish")
            return 0

        xml_payload = build_order_xml(records)
        message_id = publisher.publish_xml(
            xml_payload,
            attributes={"source": "db-scheduler-pubsub", "format": "xml"},
        )

        order_ids = [r["order_id"] for r in records]
        OrderRecord.objects.filter(order_id__in=order_ids).update(status="PUBLISHED")
        logger.info("Published %d orders as message %s", len(records), message_id)
        return len(records)
