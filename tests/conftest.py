"""Shared pytest fixtures."""

import pytest


@pytest.fixture(autouse=True)
def clear_settings_cache():
    """Prevent settings cache from leaking between tests."""

    from ahii.config.settings import get_settings

    get_settings.cache_clear()
    yield
    get_settings.cache_clear()
