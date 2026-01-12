"""Supabase implementation of Difficult expression repository."""

from supabase import AsyncClient

from app.repositories.interfaces.difficult_repository import DifficultRepository


class SupabaseDifficultRepository(DifficultRepository):
    """Supabase implementation of DifficultRepository."""

    TABLE_NAME = "difficult_expressions"

    def __init__(self, client: AsyncClient) -> None:
        """Initialize the repository with a Supabase client.

        Args:
            client: Supabase async client instance.
        """
        self._client = client

    async def get_by_id(self, id: str) -> dict | None:
        """Get a difficult entry by ID.

        Args:
            id: The difficult entry ID.

        Returns:
            Difficult entry data if found, None otherwise.
        """
        response = (
            await self._client.table(self.TABLE_NAME).select("*").eq("id", id).execute()
        )
        return response.data[0] if response.data else None

    async def get_all(self) -> list[dict]:
        """Get all difficult entries.

        Returns:
            List of all difficult entries.
        """
        response = (
            await self._client.table(self.TABLE_NAME)
            .select("*")
            .order("wrong_count", desc=True)
            .execute()
        )
        return response.data

    async def create(self, data: dict) -> dict:
        """Create a new difficult entry.

        Args:
            data: Difficult entry data.

        Returns:
            Created difficult entry.
        """
        response = await self._client.table(self.TABLE_NAME).insert(data).execute()
        return response.data[0]

    async def update(self, id: str, data: dict) -> dict | None:
        """Update a difficult entry.

        Args:
            id: The difficult entry ID.
            data: Updated difficult entry data.

        Returns:
            Updated difficult entry if found, None otherwise.
        """
        response = (
            await self._client.table(self.TABLE_NAME)
            .update(data)
            .eq("id", id)
            .execute()
        )
        return response.data[0] if response.data else None

    async def delete(self, id: str) -> bool:
        """Delete a difficult entry.

        Args:
            id: The difficult entry ID.

        Returns:
            True if deleted, False otherwise.
        """
        response = (
            await self._client.table(self.TABLE_NAME).delete().eq("id", id).execute()
        )
        return len(response.data) > 0

    async def get_by_expression_id(self, expression_id: str) -> dict | None:
        """Get a difficult entry by expression ID.

        Args:
            expression_id: The expression ID.

        Returns:
            Difficult entry if found, None otherwise.
        """
        response = (
            await self._client.table(self.TABLE_NAME)
            .select("*")
            .eq("expression_id", expression_id)
            .execute()
        )
        return response.data[0] if response.data else None

    async def delete_by_expression_id(self, expression_id: str) -> bool:
        """Delete a difficult entry by expression ID.

        Args:
            expression_id: The expression ID.

        Returns:
            True if deleted, False otherwise.
        """
        response = (
            await self._client.table(self.TABLE_NAME)
            .delete()
            .eq("expression_id", expression_id)
            .execute()
        )
        return len(response.data) > 0

    async def get_all_with_expressions(self) -> list[dict]:
        """Get all difficult entries with their expressions.

        Returns:
            List of difficult entries with expression data.
        """
        response = (
            await self._client.table(self.TABLE_NAME)
            .select("*, expressions(*)")
            .order("wrong_count", desc=True)
            .execute()
        )
        # Restructure the response to match expected format
        result = []
        for item in response.data:
            expression_data = item.pop("expressions", None)
            item["expression"] = expression_data
            result.append(item)
        return result

    async def increment_wrong_count(self, expression_id: str) -> dict | None:
        """Increment the wrong count for an expression.

        Args:
            expression_id: The expression ID.

        Returns:
            Updated difficult entry if found, None otherwise.
        """
        # First get the current entry
        existing = await self.get_by_expression_id(expression_id)
        if not existing:
            return None

        # Increment wrong_count
        new_count = existing.get("wrong_count", 0) + 1
        response = (
            await self._client.table(self.TABLE_NAME)
            .update({"wrong_count": new_count})
            .eq("expression_id", expression_id)
            .execute()
        )
        return response.data[0] if response.data else None
