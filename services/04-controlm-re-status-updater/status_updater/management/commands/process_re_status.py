import logging
import sys

from django.core.management.base import BaseCommand

from status_updater.services.processor import process_re_status_records

logger = logging.getLogger(__name__)


class Command(BaseCommand):
    help = "Control-M triggered job: pick RE status records and update via API"

    def add_arguments(self, parser):
        parser.add_argument(
            "--dry-run",
            action="store_true",
            help="Report record count without making API calls",
        )

    def handle(self, *args, **options):
        logging.basicConfig(
            level=logging.INFO,
            format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        )

        if options["dry_run"]:
            from django.conf import settings
            from status_updater.models import OrderStatus

            count = OrderStatus.objects.filter(status=settings.TARGET_STATUS_VALUE).count()
            self.stdout.write(self.style.WARNING(f"Dry run: {count} record(s) with RE status"))
            return

        result = process_re_status_records()
        self.stdout.write(
            self.style.SUCCESS(
                f"Completed: {result['processed']} processed, {result['failed']} failed"
            )
        )

        if result["failed"] > 0:
            sys.exit(1)
