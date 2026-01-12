"""Supabase implementation of Expression repository."""

from supabase import AsyncClient

from app.repositories.interfaces.expression_repository import ExpressionRepository


class SupabaseExpressionRepository(ExpressionRepository):
    """Supabase implementation of ExpressionRepository."""

    TABLE_NAME = "expressions"

    def __init__(self, client: AsyncClient) -> None:
        """Initialize the repository with a Supabase client.

        Args:
            client: Supabase async client instance.
        """
        self._client = client

    async def get_by_id(self, id: str) -> dict | None:
        """Get an expression by ID.

        Args:
            id: The expression ID.

        Returns:
            Expression data if found, None otherwise.
        """
        response = (
            await self._client.table(self.TABLE_NAME).select("*").eq("id", id).execute()
        )
        return response.data[0] if response.data else None

    async def get_all(self) -> list[dict]:
        """Get all expressions.

        Returns:
            List of all expressions.
        """
        response = (
            await self._client.table(self.TABLE_NAME)
            .select("*")
            .order("created_at", desc=True)
            .execute()
        )
        return response.data

    async def create(self, data: dict) -> dict:
        """Create a new expression.

        Args:
            data: Expression data.

        Returns:
            Created expression.
        """
        response = await self._client.table(self.TABLE_NAME).insert(data).execute()
        return response.data[0]

    async def update(self, id: str, data: dict) -> dict | None:
        """Update an expression.

        Args:
            id: The expression ID.
            data: Updated expression data.

        Returns:
            Updated expression if found, None otherwise.
        """
        response = (
            await self._client.table(self.TABLE_NAME)
            .update(data)
            .eq("id", id)
            .execute()
        )
        return response.data[0] if response.data else None

    async def delete(self, id: str) -> bool:
        """Delete an expression.

        Args:
            id: The expression ID.

        Returns:
            True if deleted, False otherwise.
        """
        response = (
            await self._client.table(self.TABLE_NAME).delete().eq("id", id).execute()
        )
        return len(response.data) > 0

    async def get_by_lesson_id(self, lesson_id: str) -> list[dict]:
        """Get all expressions for a specific lesson.

        Args:
            lesson_id: The lesson ID.

        Returns:
            List of expressions for the lesson.
        """
        response = (
            await self._client.table(self.TABLE_NAME)
            .select("*")
            .eq("lesson_id", lesson_id)
            .order("created_at", desc=False)
            .execute()
        )
        return response.data

    async def batch_create(self, expressions: list[dict]) -> list[dict]:
        """Create multiple expressions at once.

        Args:
            expressions: List of expression data dictionaries.

        Returns:
            List of created expressions.
        """
        if not expressions:
            return []
        response = (
            await self._client.table(self.TABLE_NAME).insert(expressions).execute()
        )
        return response.data

    async def get_random(self, limit: int = 20) -> list[dict]:
        """Get random expressions for quiz.

        Uses PostgreSQL's random() function for random ordering.

        Args:
            limit: Maximum number of expressions to return.

        Returns:
            List of random expressions.
        """
        # Supabase/PostgreSQL random ordering
        response = await self._client.rpc(
            "get_random_expressions", {"limit_count": limit}
        ).execute()

        # Fallback if RPC not available - get all and let service randomize
        if not response.data:
            response = (
                await self._client.table(self.TABLE_NAME)
                .select("*")
                .limit(limit * 3)
                .execute()
            )

        return response.data[:limit] if response.data else []
