
from src.utilities.test_data_factory import TestDataFactory


def test_create_user():
    user = TestDataFactory.create_user()

    assert user["first_name"] == "Test"
    assert user["email"].startswith("testuser_")
    assert user["email"].endswith("@example.com")
    assert user["password"] == "TestPassword123"
    assert len(user["phone"]) == 10


def test_create_unique_users():
    user1 = TestDataFactory.create_user()
    user2 = TestDataFactory.create_user()

    assert user1["email"] != user2["email"]


def test_create_invalid_user():
    user = TestDataFactory.create_invalid_user()

    assert user["email"] == "invalid@example.com"
    assert user["password"] == "WrongPassword123"
