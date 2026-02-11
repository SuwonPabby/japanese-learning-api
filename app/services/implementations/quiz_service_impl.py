"""Quiz service implementation."""

import random

from app.models import QuizData, QuizExpression
from app.repositories.interfaces import DifficultRepository, ExpressionRepository
from app.services.interfaces import QuizService
from app.utils.furigana import generate_furigana_html


class QuizServiceImpl(QuizService):
    """Implementation of QuizService."""

    def __init__(
        self,
        expression_repository: ExpressionRepository,
        difficult_repository: DifficultRepository,
    ) -> None:
        """Initialize the service with repositories.

        Args:
            expression_repository: Expression repository instance.
            difficult_repository: Difficult repository instance.
        """
        self._expression_repo = expression_repository
        self._difficult_repo = difficult_repository

    async def get_lesson_quiz(self, lesson_id: str) -> QuizData:
        """Get quiz data for a specific lesson.

        Args:
            lesson_id: The lesson ID.

        Returns:
            Quiz data with expressions from the lesson.
        """
        expressions = await self._expression_repo.get_by_lesson_id(lesson_id)

        # Shuffle expressions for quiz
        shuffled = list(expressions)
        random.shuffle(shuffled)

        quiz_expressions = [
            QuizExpression(
                id=expr["id"],
                japanese=expr["japanese"],
                korean=expr["korean"],
                reading=expr.get("reading"),
                furigana_html=generate_furigana_html(expr.get("japanese", "")),
            )
            for expr in shuffled
        ]

        return QuizData(
            expressions=quiz_expressions,
            total_count=len(quiz_expressions),
        )

    async def get_all_quiz(self, limit: int = 20) -> QuizData:
        """Get quiz data from all expressions.

        Args:
            limit: Maximum number of expressions.

        Returns:
            Quiz data with random expressions.
        """
        # Try to get random expressions from repository
        expressions = await self._expression_repo.get_random(limit)

        # Additional shuffle for better randomness
        shuffled = list(expressions)
        random.shuffle(shuffled)

        # Take only the limit amount
        selected = shuffled[:limit]

        quiz_expressions = [
            QuizExpression(
                id=expr["id"],
                japanese=expr["japanese"],
                korean=expr["korean"],
                reading=expr.get("reading"),
                furigana_html=generate_furigana_html(expr.get("japanese", "")),
            )
            for expr in selected
        ]

        return QuizData(
            expressions=quiz_expressions,
            total_count=len(quiz_expressions),
        )

    async def get_difficult_quiz(self) -> QuizData:
        """Get quiz data from difficult expressions.

        Returns:
            Quiz data with difficult expressions.
        """
        difficult_entries = await self._difficult_repo.get_all_with_expressions()

        # Extract expressions from difficult entries
        expressions = []
        for entry in difficult_entries:
            expr = entry.get("expression")
            if expr:
                expressions.append(expr)

        # Shuffle expressions
        random.shuffle(expressions)

        quiz_expressions = [
            QuizExpression(
                id=expr["id"],
                japanese=expr["japanese"],
                korean=expr["korean"],
                reading=expr.get("reading"),
                furigana_html=generate_furigana_html(expr.get("japanese", "")),
            )
            for expr in expressions
        ]

        return QuizData(
            expressions=quiz_expressions,
            total_count=len(quiz_expressions),
        )
