import logging
import signal
import sys
import threading

from apscheduler.schedulers.background import BackgroundScheduler
from flask import Flask, jsonify

from config import Config
from services.processor import process_ftp_orders

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)

app = Flask(__name__)
scheduler = BackgroundScheduler()


def shutdown_scheduler(signum, frame):
    if scheduler.running:
        scheduler.shutdown(wait=False)
    sys.exit(0)


def start_scheduler():
    config = Config()
    scheduler.add_job(
        process_ftp_orders,
        "interval",
        minutes=config.SCHEDULER_INTERVAL_MINUTES,
        id="ftp_orders_processor",
        max_instances=1,
    )
    scheduler.start()
    logging.getLogger(__name__).info(
        "FTP processor scheduled every %d minute(s)", config.SCHEDULER_INTERVAL_MINUTES
    )


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "healthy", "service": "ftp-orders-oracle"})


@app.route("/api/v1/process", methods=["POST"])
def trigger_process():
    result = process_ftp_orders()
    return jsonify({"status": "completed", **result}), 200


if __name__ == "__main__":
    config = Config()
    signal.signal(signal.SIGINT, shutdown_scheduler)
    signal.signal(signal.SIGTERM, shutdown_scheduler)

    scheduler_thread = threading.Thread(target=start_scheduler, daemon=True)
    scheduler_thread.start()

    app.run(host="0.0.0.0", port=config.FLASK_PORT)
