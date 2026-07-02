#!/bin/sh
set -e

python -c "
import threading
import logging
from services.pubsub_consumer import PubSubConsumer

logging.basicConfig(level=logging.INFO)
consumer = PubSubConsumer()
thread = threading.Thread(target=consumer.start, daemon=True)
thread.start()
logging.getLogger(__name__).info('Pub/Sub consumer thread started')
import time
while True:
    time.sleep(3600)
" &

exec gunicorn --bind 0.0.0.0:5001 --workers 1 --threads 2 app:app
