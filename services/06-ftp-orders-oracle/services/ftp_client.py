import fnmatch
import io
import logging
from ftplib import FTP, FTP_TLS

from config import Config

logger = logging.getLogger(__name__)


class FTPClient:
    def __init__(self):
        self.config = Config()

    def _connect(self):
        if self.config.FTP_USE_TLS:
            ftp = FTP_TLS()
            ftp.connect(self.config.FTP_HOST, self.config.FTP_PORT)
            ftp.login(self.config.FTP_USER, self.config.FTP_PASSWORD)
            ftp.prot_p()
        else:
            ftp = FTP()
            ftp.connect(self.config.FTP_HOST, self.config.FTP_PORT)
            ftp.login(self.config.FTP_USER, self.config.FTP_PASSWORD)
        return ftp

    def list_matching_files(self) -> list[str]:
        ftp = self._connect()
        try:
            ftp.cwd(self.config.FTP_REMOTE_DIR)
            all_files = ftp.nlst()
            pattern = self.config.FTP_FILE_PATTERN
            matched = [f for f in all_files if fnmatch.fnmatch(f, pattern)]
            logger.info("Found %d file(s) matching %s", len(matched), pattern)
            return matched
        finally:
            ftp.quit()

    def download_file(self, filename: str) -> bytes:
        ftp = self._connect()
        try:
            ftp.cwd(self.config.FTP_REMOTE_DIR)
            buffer = io.BytesIO()
            ftp.retrbinary(f"RETR {filename}", buffer.write)
            content = buffer.getvalue()
            logger.info("Downloaded %s (%d bytes)", filename, len(content))
            return content
        finally:
            ftp.quit()

    def archive_file(self, filename: str) -> None:
        ftp = self._connect()
        try:
            ftp.cwd(self.config.FTP_REMOTE_DIR)
            archive_dir = "processed"
            try:
                ftp.cwd(archive_dir)
            except Exception:
                ftp.mkd(archive_dir)
                ftp.cwd(archive_dir)
            ftp.cwd("..")
            ftp.rename(filename, f"{archive_dir}/{filename}")
            logger.info("Archived %s to %s/", filename, archive_dir)
        finally:
            ftp.quit()
