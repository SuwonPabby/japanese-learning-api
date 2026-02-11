"""Lesson service implementation."""

from app.models import (
    ExpressionBatchCreate,
    ExpressionResponse,
    LessonCreate,
    LessonResponse,
    LessonUpdate,
    LessonWithExpressions,
)
from app.repositories.interfaces import ExpressionRepository, LessonRepository
from app.services.interfaces import LessonService
from app.utils.furigana import generate_furigana_html


class LessonServiceImpl(LessonService):
    """Implementation of LessonService."""

    def __init__(
        self,
        lesson_repository: LessonRepository,
        expression_repository: ExpressionRepository,
    ) -> None:
        """Initialize the service with repositories.

        Args:
            lesson_repository: Lesson repository instance.
            expression_repository: Expression repository instance.
        """
        self._lesson_repo = lesson_repository
        self._expression_repo = expression_repository

    async def create_lesson(self, data: LessonCreate) -> LessonResponse:
        """Create a new lesson.

        Args:
            data: Lesson creation data.

        Returns:
            Created lesson.
        """
        lesson_data = data.model_dump()
        result = await self._lesson_repo.create(lesson_data)
        return LessonResponse(**result)

    async def get_all_lessons(self) -> list[LessonResponse]:
        """Get all lessons.

        Returns:
            List of all lessons.
        """
        lessons = await self._lesson_repo.get_all()
        return [LessonResponse(**lesson) for lesson in lessons]

    async def get_lesson(self, lesson_id: str) -> LessonWithExpressions | None:
        """Get a lesson with its expressions.

        Args:
            lesson_id: The lesson ID.

        Returns:
            Lesson with expressions if found, None otherwise.
        """
        lesson_data = await self._lesson_repo.get_with_expressions(lesson_id)
        if not lesson_data:
            return None

        expressions = lesson_data.pop("expressions", [])
        # 동적으로 furigana_html 생성
        expression_responses = []
        for expr in expressions:
            expr["furigana_html"] = generate_furigana_html(expr.get("japanese", ""))
            expression_responses.append(ExpressionResponse(**expr))
        
        return LessonWithExpressions(
            **lesson_data,
            expressions=expression_responses,
        )

    async def update_lesson(
        self, lesson_id: str, data: LessonUpdate
    ) -> LessonResponse | None:
        """Update a lesson.

        Args:
            lesson_id: The lesson ID.
            data: Updated lesson data.

        Returns:
            Updated lesson if found, None otherwise.
        """
        update_data = data.model_dump()
        result = await self._lesson_repo.update(lesson_id, update_data)
        if not result:
            return None
        return LessonResponse(**result)

    async def delete_lesson(self, lesson_id: str) -> bool:
        """Delete a lesson.

        Args:
            lesson_id: The lesson ID.

        Returns:
            True if deleted, False otherwise.
        """
        return await self._lesson_repo.delete(lesson_id)

    async def get_lesson_expressions(self, lesson_id: str) -> list[ExpressionResponse]:
        """Get expressions for a specific lesson.

        Args:
            lesson_id: The lesson ID.

        Returns:
            List of expressions.
        """
        expressions = await self._expression_repo.get_by_lesson_id(lesson_id)
        # 동적으로 furigana_html 생성
        result = []
        for expr in expressions:
            expr["furigana_html"] = generate_furigana_html(expr.get("japanese", ""))
            result.append(ExpressionResponse(**expr))
        return result

    async def batch_create_expressions(
        self, data: ExpressionBatchCreate
    ) -> list[ExpressionResponse]:
        """Batch create expressions for a lesson.

        Args:
            data: Batch creation data.

        Returns:
            List of created expressions.
        """
        expressions_data = [
            {"lesson_id": data.lesson_id, **expr.model_dump()}
            for expr in data.expressions
        ]
        results = await self._expression_repo.batch_create(expressions_data)
        for expr in results:
            expr["furigana_html"] = generate_furigana_html(expr.get("japanese", ""))
        return [ExpressionResponse(**expr) for expr in results]
