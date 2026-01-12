"""Difficult expression repository interface."""

from abc import abstractmethod

from app.repositories.interfaces.base import BaseRepository


class DifficultRepository(BaseRepository[dict]):
    """Repository interface for Difficult expression entities."""

    @abstractmethod
    async def get_by_expression_id(self, expression_id: str) -> dict | None:
        """Get a difficult entry by expression ID.

        Args:
            expression_id: The expression ID.

        Returns:
            Difficult entry if found, None otherwise.
        """
        ...

    @abstractmethod
    async def delete_by_expression_id(self, expression_id: str) -> bool:
        """Delete a difficult entry by expression ID.

        Args:
            expression_id: The expression ID.

        Returns:
            True if deleted successfully, False otherwise.
        """
        ...

    @abstractmethod
    async def get_all_with_expressions(self) -> list[dict]:
        """Get all difficult entries with their expressions.

        Returns:
            List of difficult entries with expression data.
        """
        ...

    @abstractmethod
    async def increment_wrong_count(self, expression_id: str) -> dict | None:
        """Increment the wrong count for an expression.

        Args:
            expression_id: The expression ID.

        Returns:
            Updated difficult entry if found, None otherwise.
        """
        ...
