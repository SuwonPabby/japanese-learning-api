"""Pytest configuration and fixtures."""

from collections.abc import AsyncGenerator

import pytest
from fastapi import FastAPI
from httpx import ASGITransport, AsyncClient

from app.core.config import Settings
from app.core.container import Container, reset_container
from app.main import create_app


@pytest.fixture
def test_settings() -> Settings:
    """Create test settings with mock values.

    Returns:
        Settings: Test configuration settings.
    """
    return Settings(
        APP_NAME="Test API",
        APP_VERSION="0.0.1",
        DEBUG=True,
        SUPABASE_URL="https://test.supabase.co",
        SUPABASE_KEY="test-key",
        GEMINI_API_KEY="test-gemini-key",
    )


@pytest.fixture
def test_container(test_settings: Settings) -> Container:
    """Create a test container with test settings.

    Args:
        test_settings: Test configuration settings.

    Returns:
        Container: Test DI container.
    """
    reset_container()
    return Container(settings=test_settings)


@pytest.fixture
def app() -> FastAPI:
    """Create a test FastAPI application.

    Returns:
        FastAPI: Test application instance.
    """
    return create_app()


@pytest.fixture
async def client(app: FastAPI) -> AsyncGenerator[AsyncClient, None]:
    """Create an async test client.

    Args:
        app: FastAPI application instance.

    Yields:
        AsyncClient: HTTP client for testing.
    """
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac
