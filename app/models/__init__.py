"""Domain models and Pydantic schemas.

This module contains:
- Domain entities (business objects)
- Pydantic schemas for API request/response validation
- DTOs (Data Transfer Objects)
"""

from app.models.difficult import DifficultCreate, DifficultResponse
from app.models.expression import (
    ExpressionBatchCreate,
    ExpressionCreate,
    ExpressionResponse,
)
from app.models.lesson import (
    LessonCreate,
    LessonResponse,
    LessonUpdate,
    LessonWithExpressions,
)
from app.models.quiz import QuizData, QuizExpression

__all__ = [
    # Lesson
    "LessonCreate",
    "LessonUpdate",
    "LessonResponse",
    "LessonWithExpressions",
    # Expression
    "ExpressionCreate",
    "ExpressionBatchCreate",
    "ExpressionResponse",
    # Difficult
    "DifficultCreate",
    "DifficultResponse",
    # Quiz
    "QuizExpression",
    "QuizData",
]
