"""Pytest configuration and fixtures."""

from collections.abc import AsyncGenerator
from datetime import datetime
from unittest.mock import AsyncMock, MagicMock

import pytest
from fastapi import FastAPI
from httpx import ASGITransport, AsyncClient

from app.core.config import Settings
from app.main import create_app
from app.repositories.interfaces import (
    DifficultRepository,
    ExpressionRepository,
    LessonRepository,
)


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


# Mock Repository Fixtures
@pytest.fixture
def mock_lesson_repository() -> MagicMock:
    """Create a mock lesson repository.

    Returns:
        MagicMock: Mocked LessonRepository.
    """
    mock = MagicMock(spec=LessonRepository)
    mock.get_by_id = AsyncMock()
    mock.get_all = AsyncMock()
    mock.create = AsyncMock()
    mock.update = AsyncMock()
    mock.delete = AsyncMock()
    mock.get_with_expressions = AsyncMock()
    return mock


@pytest.fixture
def mock_expression_repository() -> MagicMock:
    """Create a mock expression repository.

    Returns:
        MagicMock: Mocked ExpressionRepository.
    """
    mock = MagicMock(spec=ExpressionRepository)
    mock.get_by_id = AsyncMock()
    mock.get_all = AsyncMock()
    mock.create = AsyncMock()
    mock.update = AsyncMock()
    mock.delete = AsyncMock()
    mock.get_by_lesson_id = AsyncMock()
    mock.batch_create = AsyncMock()
    mock.get_random = AsyncMock()
    return mock


@pytest.fixture
def mock_difficult_repository() -> MagicMock:
    """Create a mock difficult repository.

    Returns:
        MagicMock: Mocked DifficultRepository.
    """
    mock = MagicMock(spec=DifficultRepository)
    mock.get_by_id = AsyncMock()
    mock.get_all = AsyncMock()
    mock.create = AsyncMock()
    mock.update = AsyncMock()
    mock.delete = AsyncMock()
    mock.get_by_expression_id = AsyncMock()
    mock.delete_by_expression_id = AsyncMock()
    mock.get_all_with_expressions = AsyncMock()
    mock.increment_wrong_count = AsyncMock()
    return mock


# Mock Data Fixtures
@pytest.fixture
def sample_lesson_data() -> dict:
    """Return sample lesson data.

    Returns:
        dict: Sample lesson dictionary.
    """
    now = datetime.now()
    return {
        "id": "lesson-123",
        "name": "Test Lesson",
        "audio_file_name": "audio.mp3",
        "created_at": now,
        "updated_at": now,
    }


@pytest.fixture
def sample_expression_data() -> dict:
    """Return sample expression data.

    Returns:
        dict: Sample expression dictionary.
    """
    now = datetime.now()
    return {
        "id": "expr-123",
        "lesson_id": "lesson-123",
        "japanese": "こんにちは",
        "korean": "안녕하세요",
        "reading": "konnichiwa",
        "notes": "greeting",
        "created_at": now,
    }


@pytest.fixture
def sample_difficult_data() -> dict:
    """Return sample difficult data.

    Returns:
        dict: Sample difficult dictionary.
    """
    now = datetime.now()
    return {
        "id": "diff-123",
        "expression_id": "expr-123",
        "wrong_count": 1,
        "created_at": now,
        "updated_at": now,
    }


@pytest.fixture
def sample_quiz_expressions() -> list[dict]:
    """Return sample quiz expression data.

    Returns:
        list[dict]: Sample quiz expressions list.
    """
    return [
        {
            "id": "expr-1",
            "japanese": "こんにちは",
            "korean": "안녕하세요",
            "reading": "konnichiwa",
        },
        {
            "id": "expr-2",
            "japanese": "さようなら",
            "korean": "안녕히 가세요",
            "reading": "sayounara",
        },
        {
            "id": "expr-3",
            "japanese": "ありがとう",
            "korean": "감사합니다",
            "reading": "arigatou",
        },
    ]
