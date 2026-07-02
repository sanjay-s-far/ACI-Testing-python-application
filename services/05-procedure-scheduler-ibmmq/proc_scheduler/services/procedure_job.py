import logging

from django.conf import settings
from django.db import connection

from proc_scheduler.services.ibmmq_publisher import IBMMQPublisher

logger = logging.getLogger(__name__)


def call_stored_procedure():
    proc_name = settings.STORED_PROCEDURE_NAME
    with connection.cursor() as cursor:
        cursor.callproc(proc_name)
        if cursor.description:
            columns = [col[0] for col in cursor.description]
            return [dict(zip(columns, row)) for row in cursor.fetchall()]
        return []


def run_procedure_and_publish():
    mq_publisher = IBMMQPublisher()

    try:
        results = call_stored_procedure()
    except Exception:
        logger.exception("Stored procedure %s failed", settings.STORED_PROCEDURE_NAME)
        raise

    if not results:
        logger.info("Stored procedure returned no rows")
        return 0

    published = 0
    for row in results:
        order_id = str(row.get("order_id", ""))
        status = str(row.get("status", "UPDATED"))
        message = str(row.get("message", ""))
        mq_publisher.publish_status(order_id, status, message)
        published += 1

    logger.info("Published %d status messages to IBM MQ", published)
    return published
