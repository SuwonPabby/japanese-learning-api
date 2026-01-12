"""Expression repository interface."""

from abc import abstractmethod

from app.repositories.interfaces.base import BaseRepository


class ExpressionRepository(BaseRepository[dict]):
    """Repository interface for Expression entities."""

    @abstractmethod
    async def get_by_lesson_id(self, lesson_id: str) -> list[dict]:
        """Get all expressions for a specific lesson.

        Args:
            lesson_id: The lesson ID.

        Returns:
            List of expressions for the lesson.
        """
        ...

    @abstractmethod
    async def batch_create(self, expressions: list[dict]) -> list[dict]:
        """Create multiple expressions at once.

        Args:
            expressions: List of expression data dictionaries.

        Returns:
            List of created expressions.
        """
        ...

    @abstractmethod
    async def get_random(self, limit: int = 20) -> list[dict]:
        """Get random expressions for quiz.

        Args:
            limit: Maximum number of expressions to return.

        Returns:
            List of random expressions.
        """
        ...
