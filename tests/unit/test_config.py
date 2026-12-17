"""Tests for application configuration."""

import pytest
from pydantic import ValidationError

from ahii.config.settings import Settings, get_settings


def test_default_settings():
    settings = Settings(_env_file=None)

    assert settings.app_name == "AWSD Humanitarian Incident Intelligence"
    assert settings.app_env == "development"
    assert settings.log_level == "INFO"
    assert settings.database_url is None


def test_custom_settings():
    settings = Settings(
        _env_file=None,
        app_name="AHII Test",
        app_env="testing",
        log_level="DEBUG",
    )

    assert settings.app_name == "AHII Test"
    assert settings.app_env == "testing"
    assert settings.log_level == "DEBUG"


def test_invalid_environment_is_rejected():
    with pytest.raises(ValidationError):
        Settings(_env_file=None, app_env="invalid")


def test_invalid_log_level_is_rejected():
    with pytest.raises(ValidationError):
        Settings(_env_file=None, log_level="INVALID")


def test_database_url_is_secret():
    settings = Settings(
        _env_file=None,
        database_url="mysql+pymysql://user:secret@localhost/ahii",
    )

    assert settings.database_url is not None
    assert "secret" not in str(settings.database_url)


def test_get_settings_returns_cached_instance():
    first = get_settings()
    second = get_settings()

    assert first is second
