"""Téléchargement HTTP sécurisé et traçable de fichiers."""

import hashlib
import os
import tempfile
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlparse

import requests

from ahii.utils.logging import get_logger

logger = get_logger(__name__)

DEFAULT_TIMEOUT = 60
DEFAULT_CHUNK_SIZE = 64 * 1024


class DownloadError(Exception):
    """Exception de base pour les erreurs de téléchargement."""


class DownloadIntegrityError(DownloadError):
    """Erreur déclenchée lorsque l'intégrité du fichier n'est pas vérifiée."""


@dataclass(frozen=True)
class DownloadResult:
    """Informations relatives à un fichier téléchargé avec succès."""

    path: Path
    bytes_downloaded: int
    sha256: str


def download_file(
    url: str,
    destination_dir: str | Path,
    filename: str,
    *,
    expected_size: int | None = None,
    timeout: int = DEFAULT_TIMEOUT,
    session: requests.Session | None = None,
) -> DownloadResult:
    """Télécharger un fichier et calculer son empreinte SHA-256.

    Le fichier est d'abord écrit dans un fichier temporaire situé dans
    le répertoire de destination. Il n'est publié qu'après le téléchargement
    et la vérification de son intégrité. Un fichier existant n'est jamais
    remplacé silencieusement.

    Args:
        url: Adresse HTTP ou HTTPS du fichier à télécharger.
        destination_dir: Répertoire de stockage du fichier téléchargé.
        filename: Nom du fichier de destination, sans chemin de répertoire.
        expected_size: Taille attendue du fichier, en octets (facultative).
        timeout: Délai maximal d'attente de la requête HTTP, en secondes.
        session: Session Requests facultative. Une session fournie par
            l'appelant reste ouverte après l'exécution de cette fonction.

    Returns:
        Un objet DownloadResult contenant le chemin final, la taille
        téléchargée et l'empreinte SHA-256.

    Raises:
        ValueError: Si les paramètres fournis sont invalides.
        FileExistsError: Si le fichier de destination existe déjà.
        DownloadError: Si la requête HTTP ou le téléchargement échoue.
        DownloadIntegrityError: Si le fichier est vide ou si sa taille
            ne correspond pas à la taille attendue.
    """

    parsed_url = urlparse(url)

    if parsed_url.scheme not in {"http", "https"} or not parsed_url.netloc:
        raise ValueError("Une adresse HTTP ou HTTPS valide est requise.")

    if (
        not filename
        or filename in {".", ".."}
        or Path(filename).name != filename
        or "/" in filename
        or "\\" in filename
    ):
        raise ValueError(
            "Le nom du fichier ne doit contenir aucun chemin de répertoire."
        )

    if timeout <= 0:
        raise ValueError("Le délai d'attente doit être supérieur à zéro.")

    if expected_size is not None and expected_size < 0:
        raise ValueError("La taille attendue ne peut pas être négative.")

    destination = Path(destination_dir)
    destination.mkdir(parents=True, exist_ok=True)

    destination_path = destination / filename

    if destination_path.exists():
        raise FileExistsError(
            f"Le fichier de destination existe déjà : {destination_path}"
        )

    # Déterminer si la session HTTP a été créée par cette fonction.
    owns_session = session is None
    http_session = session if session is not None else requests.Session()

    response: requests.Response | None = None
    temporary_path: Path | None = None

    try:
        logger.info(
            "file_download_started",
            filename=filename,
            destination=str(destination_path),
        )

        response = http_session.get(
            url,
            stream=True,
            timeout=timeout,
        )
        response.raise_for_status()

        hasher = hashlib.sha256()
        bytes_downloaded = 0

        # Créer le fichier temporaire dans le répertoire de destination.
        # Cela garantit que les deux fichiers sont sur le même système
        # de fichiers pour la publication finale.
        with tempfile.NamedTemporaryFile(
            mode="wb",
            prefix=f".{filename}.",
            suffix=".part",
            dir=destination,
            delete=False,
        ) as temporary_file:
            temporary_path = Path(temporary_file.name)

            # Lire la réponse HTTP progressivement pour éviter de charger
            # l'intégralité du fichier en mémoire.
            for chunk in response.iter_content(
                chunk_size=DEFAULT_CHUNK_SIZE
            ):
                if not chunk:
                    continue

                temporary_file.write(chunk)
                hasher.update(chunk)
                bytes_downloaded += len(chunk)

            # Vider les tampons et forcer l'écriture sur le disque.
            temporary_file.flush()
            os.fsync(temporary_file.fileno())

        if bytes_downloaded == 0:
            raise DownloadIntegrityError(
                "Le fichier téléchargé est vide."
            )

        # Comparer la taille réelle à la taille annoncée par la source,
        # lorsque cette information est disponible.
        if (
            expected_size is not None
            and bytes_downloaded != expected_size
        ):
            raise DownloadIntegrityError(
                "La taille du fichier téléchargé ne correspond pas "
                "à la taille attendue : "
                f"{expected_size} octets attendus, "
                f"{bytes_downloaded} octets reçus."
            )

        checksum = hasher.hexdigest()

        # Publier le fichier sans remplacer un éventuel fichier existant.
        # Le lien physique évite une écriture directe sur le fichier final.
        os.link(temporary_path, destination_path)

        logger.info(
            "file_download_completed",
            filename=filename,
            bytes_downloaded=bytes_downloaded,
            sha256=checksum,
        )

        return DownloadResult(
            path=destination_path.resolve(),
            bytes_downloaded=bytes_downloaded,
            sha256=checksum,
        )

    except requests.exceptions.RequestException as exc:
        logger.error(
            "file_download_http_error",
            filename=filename,
            error=str(exc),
        )
        raise DownloadError(
            "Impossible de télécharger le fichier demandé."
        ) from exc

    finally:
        # Fermer systématiquement la réponse HTTP.
        if response is not None:
            response.close()

        # Fermer uniquement les sessions créées par cette fonction.
        if owns_session:
            http_session.close()

        # Supprimer le fichier temporaire, même après une erreur.
        if temporary_path is not None and temporary_path.exists():
            temporary_path.unlink()
