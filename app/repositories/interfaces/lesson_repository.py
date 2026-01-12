"""Lesson repository interface."""

from abc import abstractmethod

from app.repositories.interfaces.base import BaseRepository


class LessonRepository(BaseRepository[dict]):
    """Repository interface for Lesson entities."""

    @abstractmethod
    async def get_with_expressions(self, id: str) -> dict | None:
        """Get a lesson with its expressions.

        Args:
            id: The lesson ID.

        Returns:
            Lesson with expressions if found, None otherwise.
        """
        ...
