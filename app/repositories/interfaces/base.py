"""Base repository interface defining common CRUD operations."""

from abc import ABC, abstractmethod


class BaseRepository[T](ABC):
    """Abstract base repository defining standard CRUD operations.

    All repository implementations should inherit from this class
    and implement its abstract methods.
    """

    @abstractmethod
    async def get_by_id(self, id: str) -> T | None:
        """Get a single entity by its ID.

        Args:
            id: The unique identifier of the entity.

        Returns:
            The entity if found, None otherwise.
        """
        ...

    @abstractmethod
    async def get_all(self) -> list[T]:
        """Get all entities.

        Returns:
            List of all entities.
        """
        ...

    @abstractmethod
    async def create(self, data: dict) -> T:
        """Create a new entity.

        Args:
            data: Dictionary containing entity data.

        Returns:
            The created entity.
        """
        ...

    @abstractmethod
    async def update(self, id: str, data: dict) -> T | None:
        """Update an existing entity.

        Args:
            id: The unique identifier of the entity.
            data: Dictionary containing updated entity data.

        Returns:
            The updated entity if found, None otherwise.
        """
        ...

    @abstractmethod
    async def delete(self, id: str) -> bool:
        """Delete an entity by its ID.

        Args:
            id: The unique identifier of the entity.

        Returns:
            True if deleted successfully, False otherwise.
        """
        ...
