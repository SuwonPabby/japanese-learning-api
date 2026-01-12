"""Repository interfaces."""

from app.repositories.interfaces.base import BaseRepository
from app.repositories.interfaces.difficult_repository import DifficultRepository
from app.repositories.interfaces.expression_repository import ExpressionRepository
from app.repositories.interfaces.lesson_repository import LessonRepository

__all__ = [
    "BaseRepository",
    "LessonRepository",
    "ExpressionRepository",
    "DifficultRepository",
]
