"""Mock implementation of Lesson repository for testing."""

import uuid
from datetime import datetime, timezone

from app.repositories.interfaces.lesson_repository import LessonRepository


class MockLessonRepository(LessonRepository):
    """In-memory mock implementation of LessonRepository for testing."""

    def __init__(self) -> None:
        """Initialize the mock repository with empty storage."""
        self._lessons: dict[str, dict] = {}
        self._expressions: dict[str, list[dict]] = {}

    def set_expressions_store(self, expressions_store: dict[str, list[dict]]) -> None:
        """Set the expressions store for join queries.

        Args:
            expressions_store: Reference to expressions storage from MockExpressionRepository.
        """
        self._expressions = expressions_store

    async def get_by_id(self, id: str) -> dict | None:
        """Get a lesson by ID.

        Args:
            id: The lesson ID.

        Returns:
            Lesson data if found, None otherwise.
        """
        return self._lessons.get(id)

    async def get_all(self) -> list[dict]:
        """Get all lessons.

        Returns:
            List of all lessons sorted by created_at descending.
        """
        lessons = list(self._lessons.values())
        return sorted(lessons, key=lambda x: x.get("created_at", ""), reverse=True)

    async def create(self, data: dict) -> dict:
        """Create a new lesson.

        Args:
            data: Lesson data.

        Returns:
            Created lesson with generated ID and timestamps.
        """
        lesson_id = data.get("id") or str(uuid.uuid4())
        now = datetime.now(timezone.utc).isoformat()

        lesson = {
            "id": lesson_id,
            **data,
            "created_at": data.get("created_at") or now,
            "updated_at": data.get("updated_at") or now,
        }

        self._lessons[lesson_id] = lesson
        return lesson

    async def update(self, id: str, data: dict) -> dict | None:
        """Update a lesson.

        Args:
            id: The lesson ID.
            data: Updated lesson data.

        Returns:
            Updated lesson if found, None otherwise.
        """
        if id not in self._lessons:
            return None

        now = datetime.now(timezone.utc).isoformat()
        self._lessons[id] = {
            **self._lessons[id],
            **data,
            "updated_at": now,
        }
        return self._lessons[id]

    async def delete(self, id: str) -> bool:
        """Delete a lesson.

        Args:
            id: The lesson ID.

        Returns:
            True if deleted, False otherwise.
        """
        if id in self._lessons:
            del self._lessons[id]
            return True
        return False

    async def get_with_expressions(self, id: str) -> dict | None:
        """Get a lesson with its expressions.

        Args:
            id: The lesson ID.

        Returns:
            Lesson with expressions if found, None otherwise.
        """
        lesson = self._lessons.get(id)
        if lesson is None:
            return None

        # Get expressions for this lesson
        expressions = self._expressions.get(id, [])

        return {
            **lesson,
            "expressions": expressions,
        }

    def clear(self) -> None:
        """Clear all data from the repository."""
        self._lessons.clear()

    def seed(self, lessons: list[dict]) -> None:
        """Seed the repository with initial data.

        Args:
            lessons: List of lesson dictionaries to seed.
        """
        for lesson in lessons:
            lesson_id = lesson.get("id") or str(uuid.uuid4())
            self._lessons[lesson_id] = {**lesson, "id": lesson_id}
