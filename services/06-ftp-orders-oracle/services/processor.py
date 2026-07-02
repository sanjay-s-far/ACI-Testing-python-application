import logging

from services.ftp_client import FTPClient
from services.oracle_repository import OracleRepository
from services.xml_parser import parse_orders_xml

logger = logging.getLogger(__name__)


def process_ftp_orders():
    ftp = FTPClient()
    oracle = OracleRepository()

    files = ftp.list_matching_files()
    if not files:
        logger.info("No matching FTP files found")
        return {"files_processed": 0, "orders_upserted": 0}

    files_processed = 0
    orders_upserted = 0

    for filename in files:
        try:
            content = ftp.download_file(filename)
            orders = parse_orders_xml(content)
            count = oracle.upsert_orders(orders)
            orders_upserted += count
            ftp.archive_file(filename)
            files_processed += 1
            logger.info("Processed file %s with %d orders", filename, count)
        except Exception:
            logger.exception("Failed to process file %s", filename)

    return {"files_processed": files_processed, "orders_upserted": orders_upserted}
