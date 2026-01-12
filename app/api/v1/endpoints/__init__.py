"""API v1 endpoints."""

from app.api.v1.endpoints.difficult import router as difficult_router
from app.api.v1.endpoints.expressions import router as expressions_router
from app.api.v1.endpoints.health import router as health_router
from app.api.v1.endpoints.lessons import router as lessons_router
from app.api.v1.endpoints.quiz import router as quiz_router
from app.api.v1.endpoints.stt import router as stt_router

__all__ = [
    "lessons_router",
    "expressions_router",
    "quiz_router",
    "difficult_router",
    "stt_router",
    "health_router",
]
