
import pytest

from src.api.validators.schema_validator import SchemaValidator


def test_valid_user_schema():
    user = {
        "id": 1,
        "name": "Test User",
        "email": "test@example.com",
    }

    SchemaValidator.validate_response(
        user,
        "user_schema.json",
    )


def test_invalid_user_schema():
    user = {
        "id": "invalid",
        "name": "Test User",
        "email": "test@example.com",
    }

    with pytest.raises(Exception):
        SchemaValidator.validate_response(
            user,
            "user_schema.json",
        )


def test_missing_required_field():
    user = {
        "id": 1,
        "name": "Test User",
    }

    with pytest.raises(Exception):
        SchemaValidator.validate_response(
            user,
            "user_schema.json",
        )
