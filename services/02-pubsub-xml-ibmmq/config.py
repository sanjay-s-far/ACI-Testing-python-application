import logging
import os

from dotenv import load_dotenv

load_dotenv()


class Config:
    GCP_PROJECT_ID = os.getenv("GCP_PROJECT_ID", "")
    PUBSUB_SUBSCRIPTION = os.getenv("PUBSUB_SUBSCRIPTION", "order-events-xml-sub")
    IBM_MQ_HOST = os.getenv("IBM_MQ_HOST", "localhost")
    IBM_MQ_PORT = int(os.getenv("IBM_MQ_PORT", "1414"))
    IBM_MQ_QUEUE_MANAGER = os.getenv("IBM_MQ_QUEUE_MANAGER", "QM1")
    IBM_MQ_CHANNEL = os.getenv("IBM_MQ_CHANNEL", "DEV.APP.SVRCONN")
    IBM_MQ_QUEUE = os.getenv("IBM_MQ_QUEUE", "ORDER.OUTBOUND")
    IBM_MQ_USER = os.getenv("IBM_MQ_USER", "")
    IBM_MQ_PASSWORD = os.getenv("IBM_MQ_PASSWORD", "")
    IBM_MQ_MOCK_MODE = os.getenv("IBM_MQ_MOCK_MODE", "true").lower() == "true"
    FLASK_PORT = int(os.getenv("FLASK_PORT", "5001"))
