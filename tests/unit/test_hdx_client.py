"""Unit tests for the HDX API client."""

from unittest.mock import Mock

import pytest
import requests

from ahii.ingestion.hdx_client import (
    HDXAPIError,
    HDXClient,
    HDXClientError,
)


@pytest.fixture
def mock_session():
    """Provide a mocked HTTP session."""

    return Mock(spec=requests.Session)


@pytest.fixture
def client(mock_session):
    """Provide an HDX client with a mocked session."""

    return HDXClient(session=mock_session)


def test_client_initialization(mock_session):
    client = HDXClient(
        base_url="https://example.com/api/",
        timeout=15,
        session=mock_session,
    )

    assert client.base_url == "https://example.com/api"
    assert client.timeout == 15
    assert client.session is mock_session


def test_invalid_timeout_is_rejected():
    with pytest.raises(ValueError):
        HDXClient(timeout=0)


def test_empty_resource_id_is_rejected(client):
    with pytest.raises(ValueError):
        client.get_resource_metadata("")


def test_successful_resource_metadata_retrieval(client, mock_session):
    expected_metadata = {
        "id": "resource-123",
        "name": "humanitarian-data.csv",
        "format": "CSV",
    }

    response = Mock()
    response.json.return_value = {
        "success": True,
        "result": expected_metadata,
    }

    mock_session.get.return_value = response

    result = client.get_resource_metadata("resource-123")

    assert result == expected_metadata

    mock_session.get.assert_called_once_with(
        "https://data.humdata.org/api/3/action/resource_show",
        params={"id": "resource-123"},
        timeout=30,
    )


def test_http_error_is_converted_to_hdx_api_error(client, mock_session):
    response = Mock()
    response.status_code = 404

    http_error = requests.exceptions.HTTPError(
        "404 Not Found",
        response=response,
    )

    mock_response = Mock()
    mock_response.raise_for_status.side_effect = http_error

    mock_session.get.return_value = mock_response

    with pytest.raises(HDXAPIError):
        client.get_resource_metadata("unknown-resource")


def test_network_error_is_converted_to_hdx_client_error(
    client,
    mock_session,
):
    mock_session.get.side_effect = requests.exceptions.ConnectionError(
        "Connection failed"
    )

    with pytest.raises(HDXClientError):
        client.get_resource_metadata("resource-123")


def test_invalid_json_is_converted_to_hdx_api_error(client, mock_session):
    response = Mock()
    response.raise_for_status.return_value = None
    response.json.side_effect = requests.exceptions.JSONDecodeError(
        "Invalid JSON",
        "invalid",
        0,
    )

    mock_session.get.return_value = response

    with pytest.raises(HDXAPIError):
        client.get_resource_metadata("resource-123")


def test_unsuccessful_api_response_is_rejected(client, mock_session):
    response = Mock()
    response.json.return_value = {
        "success": False,
        "error": {"message": "Resource not found"},
    }

    mock_session.get.return_value = response

    with pytest.raises(HDXAPIError):
        client.get_resource_metadata("resource-123")


def test_invalid_metadata_structure_is_rejected(client, mock_session):
    response = Mock()
    response.json.return_value = {
        "success": True,
        "result": None,
    }

    mock_session.get.return_value = response

    with pytest.raises(HDXAPIError):
        client.get_resource_metadata("resource-123")


def test_close_closes_http_session(client, mock_session):
    client.close()

    mock_session.close.assert_called_once()


def test_context_manager_closes_session(mock_session):
    with HDXClient(session=mock_session) as client:
        assert isinstance(client, HDXClient)

    mock_session.close.assert_called_once()
