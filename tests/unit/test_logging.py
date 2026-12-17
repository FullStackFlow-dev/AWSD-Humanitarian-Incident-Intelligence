"""Tests for structured logging configuration."""

import logging

import structlog

from ahii.config.settings import Settings
from ahii.utils.logging import configure_logging, get_logger


def test_development_logging_configuration():
    settings = Settings(_env_file=None, app_env="development")

    configure_logging(settings)

    assert logging.getLogger().level == logging.INFO

    processors = structlog.get_config()["processors"]

    assert isinstance(
        processors[-1],
        structlog.dev.ConsoleRenderer,
    )


def test_production_logging_configuration():
    settings = Settings(_env_file=None, app_env="production")

    configure_logging(settings)

    processors = structlog.get_config()["processors"]

    assert isinstance(
        processors[-1],
        structlog.processors.JSONRenderer,
    )


def test_custom_log_level():
    settings = Settings(
        _env_file=None,
        log_level="DEBUG",
    )

    configure_logging(settings)

    assert logging.getLogger().level == logging.DEBUG


def test_get_logger_returns_structlog_logger():
    configure_logging()

    logger = get_logger("ahii.test")

    assert logger is not None
