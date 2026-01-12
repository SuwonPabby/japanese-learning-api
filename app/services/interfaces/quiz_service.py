"""Quiz service interface."""

from abc import ABC, abstractmethod

from app.models import QuizData


class QuizService(ABC):
    """Service interface for Quiz operations."""

    @abstractmethod
    async def get_lesson_quiz(self, lesson_id: str) -> QuizData:
        """Get quiz data for a specific lesson.

        Args:
            lesson_id: The lesson ID.

        Returns:
            Quiz data with expressions from the lesson.
        """
        ...

    @abstractmethod
    async def get_all_quiz(self, limit: int = 20) -> QuizData:
        """Get quiz data from all expressions.

        Args:
            limit: Maximum number of expressions.

        Returns:
            Quiz data with random expressions.
        """
        ...

    @abstractmethod
    async def get_difficult_quiz(self) -> QuizData:
        """Get quiz data from difficult expressions.

        Returns:
            Quiz data with difficult expressions.
        """
        ...
