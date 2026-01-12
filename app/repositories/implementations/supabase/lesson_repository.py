"""Supabase implementation of Lesson repository."""

from supabase import AsyncClient

from app.repositories.interfaces.lesson_repository import LessonRepository


class SupabaseLessonRepository(LessonRepository):
    """Supabase implementation of LessonRepository."""

    TABLE_NAME = "lessons"

    def __init__(self, client: AsyncClient) -> None:
        """Initialize the repository with a Supabase client.

        Args:
            client: Supabase async client instance.
        """
        self._client = client

    async def get_by_id(self, id: str) -> dict | None:
        """Get a lesson by ID.

        Args:
            id: The lesson ID.

        Returns:
            Lesson data if found, None otherwise.
        """
        response = (
            await self._client.table(self.TABLE_NAME).select("*").eq("id", id).execute()
        )
        return response.data[0] if response.data else None

    async def get_all(self) -> list[dict]:
        """Get all lessons.

        Returns:
            List of all lessons.
        """
        response = (
            await self._client.table(self.TABLE_NAME)
            .select("*")
            .order("created_at", desc=True)
            .execute()
        )
        return response.data

    async def create(self, data: dict) -> dict:
        """Create a new lesson.

        Args:
            data: Lesson data.

        Returns:
            Created lesson.
        """
        response = await self._client.table(self.TABLE_NAME).insert(data).execute()
        return response.data[0]

    async def update(self, id: str, data: dict) -> dict | None:
        """Update a lesson.

        Args:
            id: The lesson ID.
            data: Updated lesson data.

        Returns:
            Updated lesson if found, None otherwise.
        """
        response = (
            await self._client.table(self.TABLE_NAME)
            .update(data)
            .eq("id", id)
            .execute()
        )
        return response.data[0] if response.data else None

    async def delete(self, id: str) -> bool:
        """Delete a lesson.

        Args:
            id: The lesson ID.

        Returns:
            True if deleted, False otherwise.
        """
        response = (
            await self._client.table(self.TABLE_NAME).delete().eq("id", id).execute()
        )
        return len(response.data) > 0

    async def get_with_expressions(self, id: str) -> dict | None:
        """Get a lesson with its expressions.

        Args:
            id: The lesson ID.

        Returns:
            Lesson with expressions if found, None otherwise.
        """
        response = (
            await self._client.table(self.TABLE_NAME)
            .select("*, expressions(*)")
            .eq("id", id)
            .execute()
        )
        return response.data[0] if response.data else None
