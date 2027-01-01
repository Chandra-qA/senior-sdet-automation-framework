
import uuid
from typing import Any


class TestDataFactory:
    """Generate dynamic test data for automation scenarios."""

    @staticmethod
    def create_user() -> dict[str, Any]:
        unique_id = uuid.uuid4().hex[:8]

        return {
            "first_name": "Test",
            "last_name": f"User{unique_id}",
            "email": f"testuser_{unique_id}@example.com",
            "password": "TestPassword123",
            "phone": "9876543210",
        }

    @staticmethod
    def create_invalid_user() -> dict[str, Any]:
        return {
            "email": "invalid@example.com",
            "password": "WrongPassword123",
        }
