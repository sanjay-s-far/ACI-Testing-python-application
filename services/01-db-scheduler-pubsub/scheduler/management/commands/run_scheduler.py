import logging
import signal
import sys

from apscheduler.schedulers.blocking import BlockingScheduler
from django.core.management.base import BaseCommand
from django.conf import settings

from scheduler.services.scheduler_job import fetch_and_publish_pending_orders

logger = logging.getLogger(__name__)


class Command(BaseCommand):
    help = "Run the DB-to-XML-to-PubSub scheduler"

    def handle(self, *args, **options):
        logging.basicConfig(
            level=logging.INFO,
            format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        )

        interval = settings.SCHEDULER_INTERVAL_MINUTES
        scheduler = BlockingScheduler()

        def shutdown(signum, frame):
            logger.info("Shutting down scheduler...")
            scheduler.shutdown(wait=False)
            sys.exit(0)

        signal.signal(signal.SIGINT, shutdown)
        signal.signal(signal.SIGTERM, shutdown)

        scheduler.add_job(
            fetch_and_publish_pending_orders,
            "interval",
            minutes=interval,
            id="fetch_and_publish",
            max_instances=1,
        )

        self.stdout.write(
            self.style.SUCCESS(
                f"Scheduler started; running every {interval} minute(s). Press Ctrl+C to stop."
            )
        )

        fetch_and_publish_pending_orders()
        scheduler.start()
