from src.core.api_client import APIClient


def test_api_client_initialization():
    client = APIClient()

    assert client.base_url.startswith("http")
    assert client.timeout > 0

    client.close()