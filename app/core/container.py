"""Dependency Injection container.

This module provides factory functions for creating service and repository instances.
Following the Dependency Inversion Principle, high-level modules depend on abstractions.
"""

from functools import lru_cache

from supabase import AsyncClient, acreate_client

from app.core.config import get_settings
from app.repositories import (
    SupabaseDifficultRepository,
    SupabaseExpressionRepository,
    SupabaseLessonRepository,
)
from app.services import (
    DifficultServiceImpl,
    GeminiSTTService,
    LessonServiceImpl,
    QuizServiceImpl,
)
from app.services.interfaces import (
    DifficultService,
    LessonService,
    QuizService,
    STTService,
)

# Supabase client singleton
_supabase_client: AsyncClient | None = None


async def get_supabase_client() -> AsyncClient:
    """Get or create Supabase async client.

    Returns:
        AsyncClient: Supabase async client instance.

    Raises:
        RuntimeError: If Supabase is not configured.
    """
    global _supabase_client

    if _supabase_client is None:
        settings = get_settings()
        if not settings.is_supabase_configured:
            raise RuntimeError(
                "Supabase is not configured. "
                "Please set SUPABASE_URL and SUPABASE_KEY environment variables."
            )
        _supabase_client = await acreate_client(
            settings.SUPABASE_URL,
            settings.SUPABASE_KEY,
        )

    return _supabase_client


async def reset_supabase_client() -> None:
    """Reset Supabase client (useful for testing)."""
    global _supabase_client
    _supabase_client = None


# Repository factory functions
async def get_lesson_repository() -> SupabaseLessonRepository:
    """Get Lesson repository instance.

    Returns:
        LessonRepository implementation.
    """
    client = await get_supabase_client()
    return SupabaseLessonRepository(client)


async def get_expression_repository() -> SupabaseExpressionRepository:
    """Get Expression repository instance.

    Returns:
        ExpressionRepository implementation.
    """
    client = await get_supabase_client()
    return SupabaseExpressionRepository(client)


async def get_difficult_repository() -> SupabaseDifficultRepository:
    """Get Difficult repository instance.

    Returns:
        DifficultRepository implementation.
    """
    client = await get_supabase_client()
    return SupabaseDifficultRepository(client)


# Service factory functions
async def get_lesson_service() -> LessonService:
    """Get Lesson service instance.

    Returns:
        LessonService implementation.
    """
    lesson_repo = await get_lesson_repository()
    expression_repo = await get_expression_repository()
    return LessonServiceImpl(lesson_repo, expression_repo)


async def get_quiz_service() -> QuizService:
    """Get Quiz service instance.

    Returns:
        QuizService implementation.
    """
    expression_repo = await get_expression_repository()
    difficult_repo = await get_difficult_repository()
    return QuizServiceImpl(expression_repo, difficult_repo)


async def get_difficult_service() -> DifficultService:
    """Get Difficult service instance.

    Returns:
        DifficultService implementation.
    """
    difficult_repo = await get_difficult_repository()
    expression_repo = await get_expression_repository()
    return DifficultServiceImpl(difficult_repo, expression_repo)


@lru_cache
def get_stt_service() -> STTService:
    """Get STT service instance.

    Returns:
        STTService implementation.

    Raises:
        RuntimeError: If Gemini API is not configured.
    """
    settings = get_settings()
    if not settings.is_gemini_configured:
        raise RuntimeError(
            "Gemini API is not configured. "
            "Please set GEMINI_API_KEY environment variable."
        )
    return GeminiSTTService(settings.GEMINI_API_KEY)
