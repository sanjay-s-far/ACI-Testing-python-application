import logging
import signal
import sys

from apscheduler.schedulers.blocking import BlockingScheduler
from django.conf import settings
from django.core.management.base import BaseCommand

from proc_scheduler.services.procedure_job import run_procedure_and_publish

logger = logging.getLogger(__name__)


class Command(BaseCommand):
    help = "Run stored procedure every 20 minutes and publish status to IBM MQ"

    def handle(self, *args, **options):
        logging.basicConfig(
            level=logging.INFO,
            format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        )

        interval = settings.SCHEDULER_INTERVAL_MINUTES
        scheduler = BlockingScheduler()

        def shutdown(signum, frame):
            logger.info("Shutting down procedure scheduler...")
            scheduler.shutdown(wait=False)
            sys.exit(0)

        signal.signal(signal.SIGINT, shutdown)
        signal.signal(signal.SIGTERM, shutdown)

        scheduler.add_job(
            run_procedure_and_publish,
            "interval",
            minutes=interval,
            id="procedure_and_publish",
            max_instances=1,
        )

        self.stdout.write(
            self.style.SUCCESS(
                f"Procedure scheduler started; running every {interval} minute(s)."
            )
        )

        run_procedure_and_publish()
        scheduler.start()
