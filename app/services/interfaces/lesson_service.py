"""Lesson service interface."""

from abc import ABC, abstractmethod

from app.models import (
    ExpressionBatchCreate,
    ExpressionResponse,
    LessonCreate,
    LessonResponse,
    LessonUpdate,
    LessonWithExpressions,
)


class LessonService(ABC):
    """Service interface for Lesson operations."""

    @abstractmethod
    async def create_lesson(self, data: LessonCreate) -> LessonResponse:
        """Create a new lesson.

        Args:
            data: Lesson creation data.

        Returns:
            Created lesson.
        """
        ...

    @abstractmethod
    async def get_all_lessons(self) -> list[LessonResponse]:
        """Get all lessons.

        Returns:
            List of all lessons.
        """
        ...

    @abstractmethod
    async def get_lesson(self, lesson_id: str) -> LessonWithExpressions | None:
        """Get a lesson with its expressions.

        Args:
            lesson_id: The lesson ID.

        Returns:
            Lesson with expressions if found, None otherwise.
        """
        ...

    @abstractmethod
    async def update_lesson(
        self, lesson_id: str, data: LessonUpdate
    ) -> LessonResponse | None:
        """Update a lesson.

        Args:
            lesson_id: The lesson ID.
            data: Updated lesson data.

        Returns:
            Updated lesson if found, None otherwise.
        """
        ...

    @abstractmethod
    async def delete_lesson(self, lesson_id: str) -> bool:
        """Delete a lesson.

        Args:
            lesson_id: The lesson ID.

        Returns:
            True if deleted, False otherwise.
        """
        ...

    @abstractmethod
    async def get_lesson_expressions(self, lesson_id: str) -> list[ExpressionResponse]:
        """Get expressions for a specific lesson.

        Args:
            lesson_id: The lesson ID.

        Returns:
            List of expressions.
        """
        ...

    @abstractmethod
    async def batch_create_expressions(
        self, data: ExpressionBatchCreate
    ) -> list[ExpressionResponse]:
        """Batch create expressions for a lesson.

        Args:
            data: Batch creation data.

        Returns:
            List of created expressions.
        """
        ...
