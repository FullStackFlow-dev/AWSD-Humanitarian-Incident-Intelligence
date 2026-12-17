"""Tests unitaires du module de téléchargement."""

import hashlib
from unittest.mock import Mock, patch

import pytest
import requests

from ahii.ingestion.download import (
    DownloadError,
    DownloadIntegrityError,
    download_file,
)


@pytest.fixture
def http_session():
    """Fournir une session HTTP simulée et une réponse prédéfinie."""

    response = Mock(spec=requests.Response)
    response.iter_content.return_value = [b"AHII ", b"", b"dataset"]

    session = Mock(spec=requests.Session)
    session.get.return_value = response

    return session, response


def test_successful_download_and_checksum(tmp_path, http_session):
    """Vérifier le téléchargement, la taille et l'empreinte SHA-256."""

    session, response = http_session
    content = b"AHII dataset"

    result = download_file(
        url="https://example.org/data.csv",
        destination_dir=tmp_path / "raw",
        filename="data.csv",
        expected_size=len(content),
        session=session,
    )

    assert result.path.exists()
    assert result.path.read_bytes() == content
    assert result.bytes_downloaded == len(content)
    assert result.sha256 == hashlib.sha256(content).hexdigest()

    session.get.assert_called_once_with(
        "https://example.org/data.csv",
        stream=True,
        timeout=60,
    )

    response.close.assert_called_once()

    # Une session fournie par l'appelant ne doit pas être fermée.
    session.close.assert_not_called()


def test_invalid_url_is_rejected(tmp_path):
    """Refuser les adresses qui ne sont pas des URL HTTP ou HTTPS."""

    with pytest.raises(ValueError):
        download_file(
            url="ftp://example.org/data.csv",
            destination_dir=tmp_path,
            filename="data.csv",
        )


def test_invalid_filename_is_rejected(tmp_path):
    """Empêcher l'utilisation d'un chemin dans le nom du fichier."""

    with pytest.raises(ValueError):
        download_file(
            url="https://example.org/data.csv",
            destination_dir=tmp_path,
            filename="../data.csv",
        )


def test_invalid_timeout_is_rejected(tmp_path):
    """Refuser un délai d'attente nul ou négatif."""

    with pytest.raises(ValueError):
        download_file(
            url="https://example.org/data.csv",
            destination_dir=tmp_path,
            filename="data.csv",
            timeout=0,
        )


def test_negative_expected_size_is_rejected(tmp_path):
    """Refuser une taille attendue négative."""

    with pytest.raises(ValueError):
        download_file(
            url="https://example.org/data.csv",
            destination_dir=tmp_path,
            filename="data.csv",
            expected_size=-1,
        )


def test_existing_destination_is_never_overwritten(
    tmp_path,
    http_session,
):
    """Préserver le contenu d'un fichier de destination existant."""

    session, _ = http_session
    destination = tmp_path / "data.csv"
    original_content = b"Original content"
    destination.write_bytes(original_content)

    with pytest.raises(FileExistsError):
        download_file(
            url="https://example.org/data.csv",
            destination_dir=tmp_path,
            filename="data.csv",
            session=session,
        )

    assert destination.read_bytes() == original_content
    session.get.assert_not_called()


def test_empty_file_is_rejected_and_temporary_file_removed(
    tmp_path,
    http_session,
):
    """Refuser un téléchargement vide et supprimer le fichier temporaire."""

    session, response = http_session
    response.iter_content.return_value = []

    with pytest.raises(DownloadIntegrityError):
        download_file(
            url="https://example.org/data.csv",
            destination_dir=tmp_path,
            filename="data.csv",
            session=session,
        )

    assert list(tmp_path.iterdir()) == []
    response.close.assert_called_once()


def test_unexpected_file_size_is_rejected(tmp_path, http_session):
    """Détecter un fichier dont la taille diffère de celle attendue."""

    session, response = http_session

    with pytest.raises(DownloadIntegrityError):
        download_file(
            url="https://example.org/data.csv",
            destination_dir=tmp_path,
            filename="data.csv",
            expected_size=999,
            session=session,
        )

    assert list(tmp_path.iterdir()) == []
    response.close.assert_called_once()


def test_http_error_is_converted_to_download_error(
    tmp_path,
    http_session,
):
    """Convertir les erreurs HTTP en erreur de téléchargement."""

    session, response = http_session
    response.raise_for_status.side_effect = requests.exceptions.HTTPError(
        "404 Not Found"
    )

    with pytest.raises(DownloadError):
        download_file(
            url="https://example.org/missing.csv",
            destination_dir=tmp_path,
            filename="data.csv",
            session=session,
        )

    response.close.assert_called_once()
    assert list(tmp_path.iterdir()) == []


def test_network_error_is_converted_to_download_error(tmp_path):
    """Gérer les erreurs de connexion au serveur distant."""

    session = Mock(spec=requests.Session)
    session.get.side_effect = requests.exceptions.ConnectionError(
        "Connexion impossible"
    )

    with pytest.raises(DownloadError):
        download_file(
            url="https://example.org/data.csv",
            destination_dir=tmp_path,
            filename="data.csv",
            session=session,
        )

    session.close.assert_not_called()
    assert list(tmp_path.iterdir()) == []


def test_interrupted_stream_is_cleaned_up(tmp_path, http_session):
    """Supprimer le fichier temporaire après une interruption du flux."""

    session, response = http_session

    def interrupted_content(chunk_size):
        """Simuler une interruption pendant la réception des données."""

        yield b"Contenu partiel"
        raise requests.exceptions.ChunkedEncodingError(
            "Transmission interrompue"
        )

    response.iter_content.side_effect = interrupted_content

    with pytest.raises(DownloadError):
        download_file(
            url="https://example.org/data.csv",
            destination_dir=tmp_path,
            filename="data.csv",
            session=session,
        )

    assert list(tmp_path.iterdir()) == []
    response.close.assert_called_once()


def test_internally_created_session_is_closed(
    tmp_path,
    http_session,
):
    """Fermer automatiquement une session créée par le module."""

    session, response = http_session

    with patch(
        "ahii.ingestion.download.requests.Session",
        return_value=session,
    ):
        result = download_file(
            url="https://example.org/data.csv",
            destination_dir=tmp_path,
            filename="data.csv",
        )

    assert result.path.exists()
    response.close.assert_called_once()
    session.close.assert_called_once()


