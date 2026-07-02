#!/bin/sh
set -e

python -c "
from apscheduler.schedulers.background import BackgroundScheduler
from config import Config
from services.processor import process_ftp_orders
import logging

logging.basicConfig(level=logging.INFO)
config = Config()
scheduler = BackgroundScheduler()
scheduler.add_job(process_ftp_orders, 'interval', minutes=config.SCHEDULER_INTERVAL_MINUTES, id='ftp_orders_processor', max_instances=1)
scheduler.start()
logging.getLogger(__name__).info('FTP scheduler started every %d minutes', config.SCHEDULER_INTERVAL_MINUTES)
import time
while True:
    time.sleep(3600)
" &

exec gunicorn --bind 0.0.0.0:5003 --workers 1 --threads 2 app:app
