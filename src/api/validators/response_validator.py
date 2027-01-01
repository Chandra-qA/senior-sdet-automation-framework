
from typing import Any

from requests import Response


class ResponseValidator:
    """Reusable API response validation methods."""

    @staticmethod
    def validate_status_code(
        response: Response,
        expected_status: int,
    ) -> None:
        assert response.status_code == expected_status, (
            f"Expected status {expected_status}, "
            f"but received {response.status_code}"
        )

    @staticmethod
    def validate_json_key(
        response: Response,
        key: str,
    ) -> None:
        response_data: Any = response.json()

        assert key in response_data, (
            f"Expected JSON response to contain key: {key}"
        )

    @staticmethod
    def validate_json_value(
        response: Response,
        key: str,
        expected_value: Any,
    ) -> None:
        response_data: Any = response.json()

        assert key in response_data, (
            f"JSON response does not contain key: {key}"
        )

        assert response_data[key] == expected_value, (
            f"Expected {key}={expected_value}, "
            f"but received {response_data[key]}"
        )
