
from unittest.mock import Mock

from src.api.services.user_service import UserService


def test_get_user(user_service):
    mock_response = Mock()
    mock_response.status_code = 200

    user_service.api_client.get = Mock(return_value=mock_response)

    response = user_service.get_user(1)

    assert response.status_code == 200
    user_service.api_client.get.assert_called_once_with("users/1")


def test_create_user(user_service):
    user_data = {
        "name": "Test User",
        "email": "test@example.com",
    }

    mock_response = Mock()
    mock_response.status_code = 201

    user_service.api_client.post = Mock(return_value=mock_response)

    response = user_service.create_user(user_data)

    assert response.status_code == 201
    user_service.api_client.post.assert_called_once_with(
        "users",
        json=user_data,
    )


def test_update_user(user_service):
    user_data = {"name": "Updated User"}

    mock_response = Mock()
    mock_response.status_code = 200

    user_service.api_client.put = Mock(return_value=mock_response)

    response = user_service.update_user(1, user_data)

    assert response.status_code == 200
    user_service.api_client.put.assert_called_once_with(
        "users/1",
        json=user_data,
    )


def test_delete_user(user_service):
    mock_response = Mock()
    mock_response.status_code = 204

    user_service.api_client.delete = Mock(return_value=mock_response)

    response = user_service.delete_user(1)

    assert response.status_code == 204
    user_service.api_client.delete.assert_called_once_with("users/1")
