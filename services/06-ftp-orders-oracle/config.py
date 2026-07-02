import os

from dotenv import load_dotenv

load_dotenv()


class Config:
    FTP_HOST = os.getenv("FTP_HOST", "localhost")
    FTP_PORT = int(os.getenv("FTP_PORT", "21"))
    FTP_USER = os.getenv("FTP_USER", "")
    FTP_PASSWORD = os.getenv("FTP_PASSWORD", "")
    FTP_REMOTE_DIR = os.getenv("FTP_REMOTE_DIR", "/incoming/orders")
    FTP_FILE_PATTERN = os.getenv("FTP_FILE_PATTERN", "ORDERS*.xml")
    FTP_USE_TLS = os.getenv("FTP_USE_TLS", "false").lower() == "true"
    ORACLE_DSN = os.getenv("ORACLE_DSN", "localhost:1521/ORCL")
    ORACLE_USER = os.getenv("ORACLE_USER", "")
    ORACLE_PASSWORD = os.getenv("ORACLE_PASSWORD", "")
    SCHEDULER_INTERVAL_MINUTES = int(os.getenv("SCHEDULER_INTERVAL_MINUTES", "10"))
    FLASK_PORT = int(os.getenv("FLASK_PORT", "5003"))
