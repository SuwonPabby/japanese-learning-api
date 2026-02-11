"""Difficult expression service implementation."""

from app.models import DifficultCreate, DifficultResponse, ExpressionResponse
from app.repositories.interfaces import DifficultRepository, ExpressionRepository
from app.services.interfaces import DifficultService
from app.utils.furigana import generate_furigana_html


class DifficultServiceImpl(DifficultService):
    """Implementation of DifficultService."""

    def __init__(
        self,
        difficult_repository: DifficultRepository,
        expression_repository: ExpressionRepository,
    ) -> None:
        """Initialize the service with repositories.

        Args:
            difficult_repository: Difficult repository instance.
            expression_repository: Expression repository instance.
        """
        self._difficult_repo = difficult_repository
        self._expression_repo = expression_repository

    async def add_difficult(self, data: DifficultCreate) -> DifficultResponse:
        """Add an expression to difficult list.

        If the expression is already in the difficult list, increment its wrong count.

        Args:
            data: Difficult creation data.

        Returns:
            Created or updated difficult entry.
        """
        # Check if already exists
        existing = await self._difficult_repo.get_by_expression_id(data.expression_id)

        if existing:
            # Increment wrong count
            updated = await self._difficult_repo.increment_wrong_count(
                data.expression_id
            )
            if updated:
                # Get expression data
                expr = await self._expression_repo.get_by_id(data.expression_id)
                if expr:
                    expr["furigana_html"] = generate_furigana_html(expr.get("japanese", ""))
                expression = ExpressionResponse(**expr) if expr else None
                return DifficultResponse(**updated, expression=expression)

        # Create new entry
        difficult_data = {
            "expression_id": data.expression_id,
            "wrong_count": 1,
        }
        result = await self._difficult_repo.create(difficult_data)

        # Get expression data
        expr = await self._expression_repo.get_by_id(data.expression_id)
        if expr:
            expr["furigana_html"] = generate_furigana_html(expr.get("japanese", ""))
        expression = ExpressionResponse(**expr) if expr else None

        return DifficultResponse(**result, expression=expression)

    async def remove_difficult(self, expression_id: str) -> bool:
        """Remove an expression from difficult list.

        Args:
            expression_id: The expression ID.

        Returns:
            True if removed, False otherwise.
        """
        return await self._difficult_repo.delete_by_expression_id(expression_id)

    async def get_all_difficult(self) -> list[DifficultResponse]:
        """Get all difficult expressions.

        Returns:
            List of difficult expressions with expression data.
        """
        entries = await self._difficult_repo.get_all_with_expressions()

        result = []
        for entry in entries:
            expr_data = entry.pop("expression", None)
            if expr_data:
                expr_data["furigana_html"] = generate_furigana_html(expr_data.get("japanese", ""))
            expression = ExpressionResponse(**expr_data) if expr_data else None
            result.append(DifficultResponse(**entry, expression=expression))

        return result

    async def increment_wrong(self, expression_id: str) -> DifficultResponse | None:
        """Increment wrong count for an expression.

        Args:
            expression_id: The expression ID.

        Returns:
            Updated difficult entry if found, None otherwise.
        """
        result = await self._difficult_repo.increment_wrong_count(expression_id)
        if not result:
            return None

        # Get expression data
        expr = await self._expression_repo.get_by_id(expression_id)
        if expr:
            expr["furigana_html"] = generate_furigana_html(expr.get("japanese", ""))
        expression = ExpressionResponse(**expr) if expr else None

        return DifficultResponse(**result, expression=expression)
