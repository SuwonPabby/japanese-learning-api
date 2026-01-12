"""Core application configuration and utilities."""

from app.core.config import Settings, get_settings
from app.core.container import (
    get_difficult_repository,
    get_difficult_service,
    get_expression_repository,
    get_lesson_repository,
    get_lesson_service,
    get_quiz_service,
    get_stt_service,
    get_supabase_client,
    reset_supabase_client,
)

__all__ = [
    # Config
    "Settings",
    "get_settings",
    # Container
    "get_supabase_client",
    "reset_supabase_client",
    "get_lesson_repository",
    "get_expression_repository",
    "get_difficult_repository",
    "get_lesson_service",
    "get_quiz_service",
    "get_difficult_service",
    "get_stt_service",
]
