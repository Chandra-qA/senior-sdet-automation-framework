
from typing import Any, Mapping
from urllib.parse import urljoin

import requests
from requests import Response, Session

from config.logging_config import get_logger
from config.settings import settings
from src.core.exceptions import APIRequestError


logger = get_logger(__name__)


class APIClient:
    """Reusable HTTP client for API automation."""

    def __init__(
        self,
        base_url: str = settings.api_base_url,
        timeout: int = settings.default_timeout,
        session: Session | None = None,
    ) -> None:
        self.base_url = base_url.rstrip("/") + "/"
        self.timeout = timeout
        self.session = session or requests.Session()

        self.session.headers.update(
            {
                "Accept": "application/json",
                "Content-Type": "application/json",
            }
        )

    def request(
        self,
        method: str,
        endpoint: str,
        *,
        params: Mapping[str, Any] | None = None,
        json: Any = None,
        data: Any = None,
        headers: Mapping[str, str] | None = None,
        timeout: int | None = None,
        **kwargs: Any,
    ) -> Response:
        """Execute an HTTP request and return the response."""

        url = urljoin(self.base_url, endpoint.lstrip("/"))

        logger.info(
            "Sending API request: %s %s",
            method.upper(),
            url,
        )

        try:
            response = self.session.request(
                method=method.upper(),
                url=url,
                params=params,
                json=json,
                data=data,
                headers=headers,
                timeout=timeout or self.timeout,
                **kwargs,
            )

            logger.info(
                "API response received: %s %s | Status: %s",
                method.upper(),
                url,
                response.status_code,
            )

            return response

        except requests.RequestException as exc:
            logger.exception(
                "API request failed: %s %s",
                method.upper(),
                url,
            )

            raise APIRequestError(
                f"API request failed: {method.upper()} {url}"
            ) from exc

    def get(self, endpoint: str, **kwargs: Any) -> Response:
        return self.request("GET", endpoint, **kwargs)

    def post(self, endpoint: str, **kwargs: Any) -> Response:
        return self.request("POST", endpoint, **kwargs)

    def put(self, endpoint: str, **kwargs: Any) -> Response:
        return self.request("PUT", endpoint, **kwargs)

    def patch(self, endpoint: str, **kwargs: Any) -> Response:
        return self.request("PATCH", endpoint, **kwargs)

    def delete(self, endpoint: str, **kwargs: Any) -> Response:
        return self.request("DELETE", endpoint, **kwargs)

    def close(self) -> None:
        """Close the underlying HTTP session."""
        self.session.close()
        logger.info("API session closed")

    def __enter__(self) -> "APIClient":
        return self

    def __exit__(self, exc_type, exc_value, traceback) -> None:
        self.close()
