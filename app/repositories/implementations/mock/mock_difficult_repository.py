"""Mock implementation of Difficult expression repository for testing."""

import uuid
from datetime import datetime, timezone

from app.repositories.interfaces.difficult_repository import DifficultRepository


class MockDifficultRepository(DifficultRepository):
    """In-memory mock implementation of DifficultRepository for testing."""

    def __init__(self) -> None:
        """Initialize the mock repository with empty storage."""
        self._difficult: dict[str, dict] = {}
        self._by_expression: dict[str, str] = {}  # expression_id -> difficult_id
        self._expressions_store: dict[str, dict] = {}

    def set_expressions_store(self, expressions_store: dict[str, dict]) -> None:
        """Set the expressions store for join queries.

        Args:
            expressions_store: Reference to expressions storage from MockExpressionRepository.
        """
        self._expressions_store = expressions_store

    async def get_by_id(self, id: str) -> dict | None:
        """Get a difficult entry by ID.

        Args:
            id: The difficult entry ID.

        Returns:
            Difficult entry data if found, None otherwise.
        """
        return self._difficult.get(id)

    async def get_all(self) -> list[dict]:
        """Get all difficult entries.

        Returns:
            List of all difficult entries sorted by wrong_count descending.
        """
        entries = list(self._difficult.values())
        return sorted(entries, key=lambda x: x.get("wrong_count", 0), reverse=True)

    async def create(self, data: dict) -> dict:
        """Create a new difficult entry.

        Args:
            data: Difficult entry data.

        Returns:
            Created difficult entry with generated ID and timestamps.
        """
        difficult_id = data.get("id") or str(uuid.uuid4())
        now = datetime.now(timezone.utc).isoformat()

        entry = {
            "id": difficult_id,
            "wrong_count": data.get("wrong_count", 1),
            **data,
            "created_at": data.get("created_at") or now,
            "updated_at": data.get("updated_at") or now,
        }

        self._difficult[difficult_id] = entry

        # Update by_expression index
        expression_id = entry.get("expression_id")
        if expression_id:
            self._by_expression[expression_id] = difficult_id

        return entry

    async def update(self, id: str, data: dict) -> dict | None:
        """Update a difficult entry.

        Args:
            id: The difficult entry ID.
            data: Updated difficult entry data.

        Returns:
            Updated difficult entry if found, None otherwise.
        """
        if id not in self._difficult:
            return None

        now = datetime.now(timezone.utc).isoformat()
        self._difficult[id] = {
            **self._difficult[id],
            **data,
            "updated_at": now,
        }
        return self._difficult[id]

    async def delete(self, id: str) -> bool:
        """Delete a difficult entry.

        Args:
            id: The difficult entry ID.

        Returns:
            True if deleted, False otherwise.
        """
        if id not in self._difficult:
            return False

        entry = self._difficult[id]
        expression_id = entry.get("expression_id")

        # Remove from by_expression index
        if expression_id and expression_id in self._by_expression:
            del self._by_expression[expression_id]

        del self._difficult[id]
        return True

    async def get_by_expression_id(self, expression_id: str) -> dict | None:
        """Get a difficult entry by expression ID.

        Args:
            expression_id: The expression ID.

        Returns:
            Difficult entry if found, None otherwise.
        """
        difficult_id = self._by_expression.get(expression_id)
        if difficult_id:
            return self._difficult.get(difficult_id)
        return None

    async def delete_by_expression_id(self, expression_id: str) -> bool:
        """Delete a difficult entry by expression ID.

        Args:
            expression_id: The expression ID.

        Returns:
            True if deleted, False otherwise.
        """
        difficult_id = self._by_expression.get(expression_id)
        if difficult_id:
            return await self.delete(difficult_id)
        return False

    async def get_all_with_expressions(self) -> list[dict]:
        """Get all difficult entries with their expressions.

        Returns:
            List of difficult entries with expression data.
        """
        result = []
        for entry in sorted(
            self._difficult.values(),
            key=lambda x: x.get("wrong_count", 0),
            reverse=True,
        ):
            expression_id = entry.get("expression_id")
            expression_data = (
                self._expressions_store.get(expression_id) if expression_id else None
            )

            result.append({
                **entry,
                "expression": expression_data,
            })

        return result

    async def increment_wrong_count(self, expression_id: str) -> dict | None:
        """Increment the wrong count for an expression.

        Args:
            expression_id: The expression ID.

        Returns:
            Updated difficult entry if found, None otherwise.
        """
        entry = await self.get_by_expression_id(expression_id)
        if not entry:
            return None

        new_count = entry.get("wrong_count", 0) + 1
        return await self.update(entry["id"], {"wrong_count": new_count})

    def clear(self) -> None:
        """Clear all data from the repository."""
        self._difficult.clear()
        self._by_expression.clear()

    def seed(self, entries: list[dict]) -> None:
        """Seed the repository with initial data.

        Args:
            entries: List of difficult entry dictionaries to seed.
        """
        for entry in entries:
            difficult_id = entry.get("id") or str(uuid.uuid4())
            item = {**entry, "id": difficult_id}
            self._difficult[difficult_id] = item

            # Update by_expression index
            expression_id = item.get("expression_id")
            if expression_id:
                self._by_expression[expression_id] = difficult_id
