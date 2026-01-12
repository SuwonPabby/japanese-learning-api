"""Service interfaces."""

from app.services.interfaces.difficult_service import DifficultService
from app.services.interfaces.lesson_service import LessonService
from app.services.interfaces.quiz_service import QuizService
from app.services.interfaces.stt_service import STTService

__all__ = [
    "LessonService",
    "QuizService",
    "STTService",
    "DifficultService",
]
