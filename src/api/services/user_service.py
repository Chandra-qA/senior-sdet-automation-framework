
from typing import Any

from requests import Response

from src.core.api_client import APIClient
from config.logging_config import get_logger

logger = get_logger(__name__)


class UserService:
    """Handle user-related API operations."""

    def __init__(self, api_client: APIClient):
        self.api_client = api_client

    def get_user(self, user_id: int) -> Response:
        logger.info("Fetching user: %s", user_id)
        return self.api_client.get(f"users/{user_id}")

    def create_user(self, user_data: dict[str, Any]) -> Response:
        logger.info("Creating user")
        return self.api_client.post("users", json=user_data)

    def update_user(
        self,
        user_id: int,
        user_data: dict[str, Any],
    ) -> Response:
        logger.info("Updating user: %s", user_id)
        return self.api_client.put(
            f"users/{user_id}",
            json=user_data,
        )

    def delete_user(self, user_id: int) -> Response:
        logger.info("Deleting user: %s", user_id)
        return self.api_client.delete(f"users/{user_id}")
