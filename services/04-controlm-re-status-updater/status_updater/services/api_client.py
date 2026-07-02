import logging

import requests
from django.conf import settings

logger = logging.getLogger(__name__)


class StatusApiClient:
    def __init__(self):
        self.base_url = settings.TARGET_API_URL
        self.token = settings.TARGET_API_TOKEN
        self.timeout = settings.API_TIMEOUT_SECONDS

    def update_status(self, order_id: str, status: str, payload: dict) -> dict:
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.token}",
        }
        body = {
            "order_id": order_id,
            "status": status,
            "data": payload,
        }

        if not self.token:
            logger.warning("TARGET_API_TOKEN not set; mock API update for order %s", order_id)
            return {"status": "mock_success", "order_id": order_id}

        response = requests.put(
            f"{self.base_url}/{order_id}",
            json=body,
            headers=headers,
            timeout=self.timeout,
        )
        response.raise_for_status()
        return response.json()
