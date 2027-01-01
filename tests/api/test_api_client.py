
from unittest.mock import Mock

import pytest
import requests

from src.core.api_client import APIClient
from src.core.exceptions import APIRequestError


@pytest.fixture
def client():
    return APIClient(
        base_url="https://api.example.com",
        timeout=10,
    )


@pytest.mark.api
@pytest.mark.smoke
def test_get_request_success(client):
    mock_response = Mock()
    mock_response.status_code = 200

    client.session.request = Mock(return_value=mock_response)

    response = client.get("/users")

    assert response.status_code == 200
    client.session.request.assert_called_once_with(
        method="GET",
        url="https://api.example.com/users",
        params=None,
        json=None,
        data=None,
        headers=None,
        timeout=10,
    )


@pytest.mark.api
def test_post_request_success(client):
    mock_response = Mock()
    mock_response.status_code = 201

    client.session.request = Mock(return_value=mock_response)

    payload = {
        "name": "Test User",
        "email": "test@example.com",
    }

    response = client.post("/users", json=payload)

    assert response.status_code == 201

    client.session.request.assert_called_once()
    call_kwargs = client.session.request.call_args.kwargs

    assert call_kwargs["method"] == "POST"
    assert call_kwargs["json"] == payload


@pytest.mark.api
def test_request_failure_raises_api_request_error(client):
    client.session.request = Mock(
        side_effect=requests.RequestException("Connection failed")
    )

    with pytest.raises(APIRequestError):
        client.get("/users")


@pytest.mark.api
def test_put_request_success(client):
    mock_response = Mock()
    mock_response.status_code = 200

    client.session.request = Mock(return_value=mock_response)

    payload = {"name": "Updated User"}

    response = client.put("/users/1", json=payload)

    assert response.status_code == 200
    assert client.session.request.call_args.kwargs["method"] == "PUT"
    assert client.session.request.call_args.kwargs["json"] == payload


@pytest.mark.api
def test_patch_request_success(client):
    mock_response = Mock()
    mock_response.status_code = 200

    client.session.request = Mock(return_value=mock_response)

    payload = {"name": "Patched User"}

    response = client.patch("/users/1", json=payload)

    assert response.status_code == 200
    assert client.session.request.call_args.kwargs["method"] == "PATCH"
    assert client.session.request.call_args.kwargs["json"] == payload


@pytest.mark.api
def test_delete_request_success(client):
    mock_response = Mock()
    mock_response.status_code = 204

    client.session.request = Mock(return_value=mock_response)

    response = client.delete("/users/1")

    assert response.status_code == 204
    assert client.session.request.call_args.kwargs["method"] == "DELETE"
