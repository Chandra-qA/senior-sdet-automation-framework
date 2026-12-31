from src.core.api_client import APIClient


def test_api_client_initialization():
    client = APIClient()

    assert client.base_url.startswith("http")
    assert client.timeout > 0

    client.close()

def test_api_client_initialization(api_client: APIClient):
    assert api_client.base_url.startswith("http")
    assert api_client.timeout > 0

    assert api_client.session.headers["Accept"] == "application/json"
    assert (
        api_client.session.headers["Content-Type"]
        == "application/json"
    )
