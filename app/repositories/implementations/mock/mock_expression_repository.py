"""Mock implementation of Expression repository for testing."""

import random
import uuid
from datetime import datetime, timezone

from app.repositories.interfaces.expression_repository import ExpressionRepository


class MockExpressionRepository(ExpressionRepository):
    """In-memory mock implementation of ExpressionRepository for testing."""

    def __init__(self) -> None:
        """Initialize the mock repository with empty storage."""
        self._expressions: dict[str, dict] = {}
        self._by_lesson: dict[str, list[dict]] = {}

    def get_expressions_by_lesson_store(self) -> dict[str, list[dict]]:
        """Get the expressions by lesson store for external access.

        Returns:
            Reference to the expressions by lesson storage.
        """
        return self._by_lesson

    async def get_by_id(self, id: str) -> dict | None:
        """Get an expression by ID.

        Args:
            id: The expression ID.

        Returns:
            Expression data if found, None otherwise.
        """
        return self._expressions.get(id)

    async def get_all(self) -> list[dict]:
        """Get all expressions.

        Returns:
            List of all expressions sorted by created_at descending.
        """
        expressions = list(self._expressions.values())
        return sorted(expressions, key=lambda x: x.get("created_at", ""), reverse=True)

    async def create(self, data: dict) -> dict:
        """Create a new expression.

        Args:
            data: Expression data.

        Returns:
            Created expression with generated ID and timestamps.
        """
        expression_id = data.get("id") or str(uuid.uuid4())
        now = datetime.now(timezone.utc).isoformat()

        expression = {
            "id": expression_id,
            **data,
            "created_at": data.get("created_at") or now,
            "updated_at": data.get("updated_at") or now,
        }

        self._expressions[expression_id] = expression

        # Update by_lesson index
        lesson_id = expression.get("lesson_id")
        if lesson_id:
            if lesson_id not in self._by_lesson:
                self._by_lesson[lesson_id] = []
            self._by_lesson[lesson_id].append(expression)

        return expression

    async def update(self, id: str, data: dict) -> dict | None:
        """Update an expression.

        Args:
            id: The expression ID.
            data: Updated expression data.

        Returns:
            Updated expression if found, None otherwise.
        """
        if id not in self._expressions:
            return None

        old_expression = self._expressions[id]
        old_lesson_id = old_expression.get("lesson_id")
        now = datetime.now(timezone.utc).isoformat()

        updated_expression = {
            **old_expression,
            **data,
            "updated_at": now,
        }
        self._expressions[id] = updated_expression

        # Update by_lesson index if lesson_id changed
        new_lesson_id = updated_expression.get("lesson_id")
        if old_lesson_id != new_lesson_id:
            # Remove from old lesson
            if old_lesson_id and old_lesson_id in self._by_lesson:
                self._by_lesson[old_lesson_id] = [
                    e for e in self._by_lesson[old_lesson_id] if e["id"] != id
                ]
            # Add to new lesson
            if new_lesson_id:
                if new_lesson_id not in self._by_lesson:
                    self._by_lesson[new_lesson_id] = []
                self._by_lesson[new_lesson_id].append(updated_expression)
        else:
            # Update in place
            if new_lesson_id and new_lesson_id in self._by_lesson:
                self._by_lesson[new_lesson_id] = [
                    updated_expression if e["id"] == id else e
                    for e in self._by_lesson[new_lesson_id]
                ]

        return updated_expression

    async def delete(self, id: str) -> bool:
        """Delete an expression.

        Args:
            id: The expression ID.

        Returns:
            True if deleted, False otherwise.
        """
        if id not in self._expressions:
            return False

        expression = self._expressions[id]
        lesson_id = expression.get("lesson_id")

        # Remove from by_lesson index
        if lesson_id and lesson_id in self._by_lesson:
            self._by_lesson[lesson_id] = [
                e for e in self._by_lesson[lesson_id] if e["id"] != id
            ]

        del self._expressions[id]
        return True

    async def get_by_lesson_id(self, lesson_id: str) -> list[dict]:
        """Get all expressions for a specific lesson.

        Args:
            lesson_id: The lesson ID.

        Returns:
            List of expressions for the lesson sorted by created_at ascending.
        """
        expressions = self._by_lesson.get(lesson_id, [])
        return sorted(expressions, key=lambda x: x.get("created_at", ""))

    async def batch_create(self, expressions: list[dict]) -> list[dict]:
        """Create multiple expressions at once.

        Args:
            expressions: List of expression data dictionaries.

        Returns:
            List of created expressions.
        """
        if not expressions:
            return []

        created = []
        for expression_data in expressions:
            created_expression = await self.create(expression_data)
            created.append(created_expression)

        return created

    async def get_random(self, limit: int = 20) -> list[dict]:
        """Get random expressions for quiz.

        Args:
            limit: Maximum number of expressions to return.

        Returns:
            List of random expressions.
        """
        all_expressions = list(self._expressions.values())

        if len(all_expressions) <= limit:
            return all_expressions

        return random.sample(all_expressions, limit)

    def clear(self) -> None:
        """Clear all data from the repository."""
        self._expressions.clear()
        self._by_lesson.clear()

    def seed(self, expressions: list[dict]) -> None:
        """Seed the repository with initial data.

        Args:
            expressions: List of expression dictionaries to seed.
        """
        for expression in expressions:
            expression_id = expression.get("id") or str(uuid.uuid4())
            expr = {**expression, "id": expression_id}
            self._expressions[expression_id] = expr

            # Update by_lesson index
            lesson_id = expr.get("lesson_id")
            if lesson_id:
                if lesson_id not in self._by_lesson:
                    self._by_lesson[lesson_id] = []
                self._by_lesson[lesson_id].append(expr)
