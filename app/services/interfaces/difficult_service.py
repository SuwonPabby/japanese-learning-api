"""Difficult expression service interface."""

from abc import ABC, abstractmethod

from app.models import DifficultCreate, DifficultResponse


class DifficultService(ABC):
    """Service interface for Difficult expression operations."""

    @abstractmethod
    async def add_difficult(self, data: DifficultCreate) -> DifficultResponse:
        """Add an expression to difficult list.

        Args:
            data: Difficult creation data.

        Returns:
            Created difficult entry.
        """
        ...

    @abstractmethod
    async def remove_difficult(self, expression_id: str) -> bool:
        """Remove an expression from difficult list.

        Args:
            expression_id: The expression ID.

        Returns:
            True if removed, False otherwise.
        """
        ...

    @abstractmethod
    async def get_all_difficult(self) -> list[DifficultResponse]:
        """Get all difficult expressions.

        Returns:
            List of difficult expressions with expression data.
        """
        ...

    @abstractmethod
    async def increment_wrong(self, expression_id: str) -> DifficultResponse | None:
        """Increment wrong count for an expression.

        Args:
            expression_id: The expression ID.

        Returns:
            Updated difficult entry if found, None otherwise.
        """
        ...
