"""Service implementations.

Services contain business logic and orchestrate operations
between repositories and external APIs.

Each service should implement an interface from the interfaces module.
"""

from app.services.implementations import (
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

__all__ = [
    # Interfaces
    "LessonService",
    "QuizService",
    "STTService",
    "DifficultService",
    # Implementations
    "LessonServiceImpl",
    "QuizServiceImpl",
    "GeminiSTTService",
    "DifficultServiceImpl",
]
