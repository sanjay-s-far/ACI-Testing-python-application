import logging

from django.conf import settings
from django.db import transaction
from django.utils import timezone

from status_updater.models import OrderStatus
from status_updater.services.api_client import StatusApiClient

logger = logging.getLogger(__name__)


def process_re_status_records():
    target_status = settings.TARGET_STATUS_VALUE
    batch_size = settings.BATCH_SIZE
    api_client = StatusApiClient()

    records = list(
        OrderStatus.objects.filter(status=target_status)
        .order_by("created_at")[:batch_size]
    )

    if not records:
        logger.info("No records with status '%s' found", target_status)
        return {"processed": 0, "failed": 0}

    processed = 0
    failed = 0

    for record in records:
        try:
            api_client.update_status(record.order_id, "PROCESSED", record.payload)
            with transaction.atomic():
                record.status = "PROCESSED"
                record.last_error = ""
                record.updated_at = timezone.now()
                record.save(update_fields=["status", "last_error", "updated_at"])
            processed += 1
            logger.info("Updated order %s via API", record.order_id)
        except Exception as exc:
            failed += 1
            with transaction.atomic():
                record.retry_count += 1
                record.last_error = str(exc)
                record.updated_at = timezone.now()
                record.save(update_fields=["retry_count", "last_error", "updated_at"])
            logger.exception("Failed to update order %s", record.order_id)

    return {"processed": processed, "failed": failed}
