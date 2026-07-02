import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = os.getenv("DJANGO_SECRET_KEY", "dev-secret-key-change-in-production")
DEBUG = os.getenv("DJANGO_DEBUG", "False").lower() == "true"
ALLOWED_HOSTS = os.getenv("DJANGO_ALLOWED_HOSTS", "*").split(",")

INSTALLED_APPS = [
    "django.contrib.contenttypes",
    "django.contrib.auth",
    "proc_scheduler",
]

MIDDLEWARE = []

ROOT_URLCONF = "config.urls"

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": os.getenv("DB_NAME", "procedure_db"),
        "USER": os.getenv("DB_USER", "postgres"),
        "PASSWORD": os.getenv("DB_PASSWORD", "postgres"),
        "HOST": os.getenv("DB_HOST", "localhost"),
        "PORT": os.getenv("DB_PORT", "5432"),
    }
}

LANGUAGE_CODE = "en-us"
TIME_ZONE = "UTC"
USE_I18N = True
USE_TZ = True

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

STORED_PROCEDURE_NAME = os.getenv("STORED_PROCEDURE_NAME", "sp_process_pending_orders")
SCHEDULER_INTERVAL_MINUTES = int(os.getenv("SCHEDULER_INTERVAL_MINUTES", "20"))

IBM_MQ_HOST = os.getenv("IBM_MQ_HOST", "localhost")
IBM_MQ_PORT = int(os.getenv("IBM_MQ_PORT", "1414"))
IBM_MQ_QUEUE_MANAGER = os.getenv("IBM_MQ_QUEUE_MANAGER", "QM1")
IBM_MQ_CHANNEL = os.getenv("IBM_MQ_CHANNEL", "DEV.APP.SVRCONN")
IBM_MQ_QUEUE = os.getenv("IBM_MQ_QUEUE", "STATUS.OUTBOUND")
IBM_MQ_USER = os.getenv("IBM_MQ_USER", "")
IBM_MQ_PASSWORD = os.getenv("IBM_MQ_PASSWORD", "")
IBM_MQ_MOCK_MODE = os.getenv("IBM_MQ_MOCK_MODE", "true").lower() == "true"
