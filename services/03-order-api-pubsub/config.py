import os

from dotenv import load_dotenv

load_dotenv()


class Config:
    GCP_PROJECT_ID = os.getenv("GCP_PROJECT_ID", "")
    PUBSUB_TOPIC = os.getenv("PUBSUB_TOPIC", "order-events-json")
    FLASK_PORT = int(os.getenv("FLASK_PORT", "5002"))
    FLASK_DEBUG = os.getenv("FLASK_DEBUG", "false").lower() == "true"
