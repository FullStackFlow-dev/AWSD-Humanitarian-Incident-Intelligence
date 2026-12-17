"""HTTP client for the Humanitarian Data Exchange (HDX) CKAN API."""

from typing import Any

import requests
from requests.exceptions import JSONDecodeError, RequestException

from ahii.utils.logging import get_logger

logger = get_logger(__name__)

DEFAULT_TIMEOUT = 30
DEFAULT_BASE_URL = "https://data.humdata.org/api/3/action"


class HDXClientError(Exception):
    """Base exception for HDX client errors."""


class HDXAPIError(HDXClientError):
    """Raised when the HDX API returns an unsuccessful response."""


class HDXClient:
    """Client for retrieving metadata from the HDX CKAN API."""

    def __init__(
        self,
        base_url: str = DEFAULT_BASE_URL,
        timeout: int = DEFAULT_TIMEOUT,
        session: requests.Session | None = None,
    ) -> None:
        if timeout <= 0:
            raise ValueError("Timeout must be greater than zero.")

        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = session or requests.Session()

    def get_resource_metadata(self, resource_id: str) -> dict[str, Any]:
        """Retrieve metadata for a resource identified by its HDX ID."""

        if not resource_id or not resource_id.strip():
            raise ValueError("Resource ID cannot be empty.")

        url = f"{self.base_url}/resource_show"
        params = {"id": resource_id}

        logger.info(
            "hdx_resource_request_started",
            resource_id=resource_id,
        )

        try:
            response = self.session.get(
                url,
                params=params,
                timeout=self.timeout,
            )
            response.raise_for_status()
            payload = response.json()

        except requests.exceptions.HTTPError as exc:
            logger.error(
                "hdx_http_error",
                resource_id=resource_id,
                status_code=exc.response.status_code if exc.response else None,
            )
            raise HDXAPIError("HDX returned an HTTP error.") from exc

        except JSONDecodeError as exc:
            logger.error("hdx_invalid_json", resource_id=resource_id)
            raise HDXAPIError("HDX returned invalid JSON.") from exc

        except RequestException as exc:
            logger.error(
                "hdx_request_error",
                resource_id=resource_id,
                error=str(exc),
            )
            raise HDXClientError("Unable to communicate with HDX.") from exc

        if not isinstance(payload, dict) or not payload.get("success"):
            logger.error(
                "hdx_api_error",
                resource_id=resource_id,
            )
            raise HDXAPIError("HDX API reported an unsuccessful operation.")

        result = payload.get("result")

        if not isinstance(result, dict):
            raise HDXAPIError("HDX returned an invalid resource metadata structure.")

        logger.info(
            "hdx_resource_request_completed",
            resource_id=resource_id,
        )

        return result

    def close(self) -> None:
        """Close the underlying HTTP session."""

        self.session.close()

    def __enter__(self) -> "HDXClient":
        return self

    def __exit__(self, *_: object) -> None:
        self.close()
