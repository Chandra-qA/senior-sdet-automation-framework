
from unittest.mock import Mock

import pytest

from src.api.validators.response_validator import ResponseValidator


@pytest.fixture
def response():
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "id": 1,
        "name": "Test User",
        "email": "test@example.com",
    }
    return mock_response


def test_validate_status_code(response):
    ResponseValidator.validate_status_code(response, 200)


def test_validate_json_key(response):
    ResponseValidator.validate_json_key(response, "name")


def test_validate_json_value(response):
    ResponseValidator.validate_json_value(
        response,
        "name",
        "Test User",
    )


def test_validate_json_value_failure(response):
    with pytest.raises(AssertionError):
        ResponseValidator.validate_json_value(
            response,
            "name",
            "Wrong User",
        )
