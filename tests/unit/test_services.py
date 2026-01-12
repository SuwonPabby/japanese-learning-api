"""Unit tests for service implementations using mock repositories."""

from datetime import datetime
from unittest.mock import AsyncMock, MagicMock

import pytest

from app.models import (
    DifficultCreate,
    ExpressionBatchCreate,
    ExpressionCreate,
    LessonCreate,
    LessonUpdate,
)
from app.repositories.interfaces import (
    DifficultRepository,
    ExpressionRepository,
    LessonRepository,
)
from app.services.implementations import (
    DifficultServiceImpl,
    LessonServiceImpl,
    QuizServiceImpl,
)


# Fixtures for mock data
@pytest.fixture
def sample_lesson_data() -> dict:
    """Return sample lesson data."""
    now = datetime.now()
    return {
        "id": "lesson-123",
        "name": "Test Lesson",
        "audio_file_name": "audio.mp3",
        "created_at": now,
        "updated_at": now,
    }


@pytest.fixture
def sample_expression_data() -> dict:
    """Return sample expression data."""
    now = datetime.now()
    return {
        "id": "expr-123",
        "lesson_id": "lesson-123",
        "japanese": "こんにちは",
        "korean": "안녕하세요",
        "reading": "konnichiwa",
        "notes": "greeting",
        "created_at": now,
    }


@pytest.fixture
def sample_difficult_data() -> dict:
    """Return sample difficult data."""
    now = datetime.now()
    return {
        "id": "diff-123",
        "expression_id": "expr-123",
        "wrong_count": 1,
        "created_at": now,
        "updated_at": now,
    }


class TestLessonService:
    """Tests for LessonServiceImpl."""

    @pytest.fixture
    def mock_lesson_repository(self) -> MagicMock:
        """Create a mock lesson repository."""
        return MagicMock(spec=LessonRepository)

    @pytest.fixture
    def mock_expression_repository(self) -> MagicMock:
        """Create a mock expression repository."""
        return MagicMock(spec=ExpressionRepository)

    @pytest.fixture
    def lesson_service(
        self,
        mock_lesson_repository: MagicMock,
        mock_expression_repository: MagicMock,
    ) -> LessonServiceImpl:
        """Create a lesson service with mock repositories."""
        return LessonServiceImpl(
            lesson_repository=mock_lesson_repository,
            expression_repository=mock_expression_repository,
        )

    async def test_create_lesson(
        self,
        lesson_service: LessonServiceImpl,
        mock_lesson_repository: MagicMock,
        sample_lesson_data: dict,
    ) -> None:
        """Test creating a lesson."""
        mock_lesson_repository.create = AsyncMock(return_value=sample_lesson_data)

        data = LessonCreate(name="Test Lesson", audio_file_name="audio.mp3")
        result = await lesson_service.create_lesson(data)

        assert result.id == sample_lesson_data["id"]
        assert result.name == sample_lesson_data["name"]
        mock_lesson_repository.create.assert_called_once()

    async def test_get_all_lessons(
        self,
        lesson_service: LessonServiceImpl,
        mock_lesson_repository: MagicMock,
        sample_lesson_data: dict,
    ) -> None:
        """Test getting all lessons."""
        mock_lesson_repository.get_all = AsyncMock(
            return_value=[sample_lesson_data, sample_lesson_data]
        )

        result = await lesson_service.get_all_lessons()

        assert len(result) == 2
        mock_lesson_repository.get_all.assert_called_once()

    async def test_get_all_lessons_empty(
        self,
        lesson_service: LessonServiceImpl,
        mock_lesson_repository: MagicMock,
    ) -> None:
        """Test getting all lessons when empty."""
        mock_lesson_repository.get_all = AsyncMock(return_value=[])

        result = await lesson_service.get_all_lessons()

        assert len(result) == 0

    async def test_get_lesson_with_expressions(
        self,
        lesson_service: LessonServiceImpl,
        mock_lesson_repository: MagicMock,
        sample_lesson_data: dict,
        sample_expression_data: dict,
    ) -> None:
        """Test getting a lesson with expressions."""
        lesson_with_expr = {
            **sample_lesson_data,
            "expressions": [sample_expression_data],
        }
        mock_lesson_repository.get_with_expressions = AsyncMock(
            return_value=lesson_with_expr
        )

        result = await lesson_service.get_lesson("lesson-123")

        assert result is not None
        assert result.id == sample_lesson_data["id"]
        assert len(result.expressions) == 1
        assert result.expressions[0].japanese == "こんにちは"

    async def test_get_lesson_not_found(
        self,
        lesson_service: LessonServiceImpl,
        mock_lesson_repository: MagicMock,
    ) -> None:
        """Test getting a lesson that doesn't exist."""
        mock_lesson_repository.get_with_expressions = AsyncMock(return_value=None)

        result = await lesson_service.get_lesson("nonexistent")

        assert result is None

    async def test_update_lesson(
        self,
        lesson_service: LessonServiceImpl,
        mock_lesson_repository: MagicMock,
        sample_lesson_data: dict,
    ) -> None:
        """Test updating a lesson."""
        updated_data = {**sample_lesson_data, "name": "Updated Lesson"}
        mock_lesson_repository.update = AsyncMock(return_value=updated_data)

        data = LessonUpdate(name="Updated Lesson")
        result = await lesson_service.update_lesson("lesson-123", data)

        assert result is not None
        assert result.name == "Updated Lesson"
        mock_lesson_repository.update.assert_called_once()

    async def test_update_lesson_not_found(
        self,
        lesson_service: LessonServiceImpl,
        mock_lesson_repository: MagicMock,
    ) -> None:
        """Test updating a lesson that doesn't exist."""
        mock_lesson_repository.update = AsyncMock(return_value=None)

        data = LessonUpdate(name="Updated Lesson")
        result = await lesson_service.update_lesson("nonexistent", data)

        assert result is None

    async def test_delete_lesson(
        self,
        lesson_service: LessonServiceImpl,
        mock_lesson_repository: MagicMock,
    ) -> None:
        """Test deleting a lesson."""
        mock_lesson_repository.delete = AsyncMock(return_value=True)

        result = await lesson_service.delete_lesson("lesson-123")

        assert result is True
        mock_lesson_repository.delete.assert_called_once_with("lesson-123")

    async def test_delete_lesson_not_found(
        self,
        lesson_service: LessonServiceImpl,
        mock_lesson_repository: MagicMock,
    ) -> None:
        """Test deleting a lesson that doesn't exist."""
        mock_lesson_repository.delete = AsyncMock(return_value=False)

        result = await lesson_service.delete_lesson("nonexistent")

        assert result is False

    async def test_get_lesson_expressions(
        self,
        lesson_service: LessonServiceImpl,
        mock_expression_repository: MagicMock,
        sample_expression_data: dict,
    ) -> None:
        """Test getting expressions for a lesson."""
        mock_expression_repository.get_by_lesson_id = AsyncMock(
            return_value=[sample_expression_data]
        )

        result = await lesson_service.get_lesson_expressions("lesson-123")

        assert len(result) == 1
        assert result[0].japanese == "こんにちは"
        mock_expression_repository.get_by_lesson_id.assert_called_once_with(
            "lesson-123"
        )

    async def test_batch_create_expressions(
        self,
        lesson_service: LessonServiceImpl,
        mock_expression_repository: MagicMock,
        sample_expression_data: dict,
    ) -> None:
        """Test batch creating expressions."""
        mock_expression_repository.batch_create = AsyncMock(
            return_value=[sample_expression_data]
        )

        data = ExpressionBatchCreate(
            lesson_id="lesson-123",
            expressions=[
                ExpressionCreate(japanese="こんにちは", korean="안녕하세요"),
            ],
        )
        result = await lesson_service.batch_create_expressions(data)

        assert len(result) == 1
        mock_expression_repository.batch_create.assert_called_once()


class TestQuizService:
    """Tests for QuizServiceImpl."""

    @pytest.fixture
    def mock_expression_repository(self) -> MagicMock:
        """Create a mock expression repository."""
        return MagicMock(spec=ExpressionRepository)

    @pytest.fixture
    def mock_difficult_repository(self) -> MagicMock:
        """Create a mock difficult repository."""
        return MagicMock(spec=DifficultRepository)

    @pytest.fixture
    def quiz_service(
        self,
        mock_expression_repository: MagicMock,
        mock_difficult_repository: MagicMock,
    ) -> QuizServiceImpl:
        """Create a quiz service with mock repositories."""
        return QuizServiceImpl(
            expression_repository=mock_expression_repository,
            difficult_repository=mock_difficult_repository,
        )

    async def test_get_lesson_quiz(
        self,
        quiz_service: QuizServiceImpl,
        mock_expression_repository: MagicMock,
        sample_expression_data: dict,
    ) -> None:
        """Test getting quiz for a lesson."""
        mock_expression_repository.get_by_lesson_id = AsyncMock(
            return_value=[sample_expression_data]
        )

        result = await quiz_service.get_lesson_quiz("lesson-123")

        assert result.total_count == 1
        assert len(result.expressions) == 1
        assert result.expressions[0].japanese == "こんにちは"

    async def test_get_lesson_quiz_empty(
        self,
        quiz_service: QuizServiceImpl,
        mock_expression_repository: MagicMock,
    ) -> None:
        """Test getting quiz for a lesson with no expressions."""
        mock_expression_repository.get_by_lesson_id = AsyncMock(return_value=[])

        result = await quiz_service.get_lesson_quiz("lesson-123")

        assert result.total_count == 0
        assert len(result.expressions) == 0

    async def test_get_all_quiz(
        self,
        quiz_service: QuizServiceImpl,
        mock_expression_repository: MagicMock,
        sample_expression_data: dict,
    ) -> None:
        """Test getting quiz from all expressions."""
        expressions = [{**sample_expression_data, "id": f"expr-{i}"} for i in range(5)]
        mock_expression_repository.get_random = AsyncMock(return_value=expressions)

        result = await quiz_service.get_all_quiz(limit=5)

        assert result.total_count == 5
        mock_expression_repository.get_random.assert_called_once_with(5)

    async def test_get_all_quiz_with_limit(
        self,
        quiz_service: QuizServiceImpl,
        mock_expression_repository: MagicMock,
        sample_expression_data: dict,
    ) -> None:
        """Test getting quiz with custom limit."""
        expressions = [sample_expression_data for _ in range(10)]
        mock_expression_repository.get_random = AsyncMock(return_value=expressions)

        result = await quiz_service.get_all_quiz(limit=10)

        assert result.total_count == 10
        mock_expression_repository.get_random.assert_called_once_with(10)

    async def test_get_difficult_quiz(
        self,
        quiz_service: QuizServiceImpl,
        mock_difficult_repository: MagicMock,
        sample_expression_data: dict,
        sample_difficult_data: dict,
    ) -> None:
        """Test getting quiz from difficult expressions."""
        difficult_entries = [
            {
                **sample_difficult_data,
                "expression": sample_expression_data,
            }
        ]
        mock_difficult_repository.get_all_with_expressions = AsyncMock(
            return_value=difficult_entries
        )

        result = await quiz_service.get_difficult_quiz()

        assert result.total_count == 1
        assert result.expressions[0].japanese == "こんにちは"

    async def test_get_difficult_quiz_empty(
        self,
        quiz_service: QuizServiceImpl,
        mock_difficult_repository: MagicMock,
    ) -> None:
        """Test getting quiz when no difficult expressions."""
        mock_difficult_repository.get_all_with_expressions = AsyncMock(return_value=[])

        result = await quiz_service.get_difficult_quiz()

        assert result.total_count == 0
        assert len(result.expressions) == 0

    async def test_get_difficult_quiz_with_null_expression(
        self,
        quiz_service: QuizServiceImpl,
        mock_difficult_repository: MagicMock,
        sample_difficult_data: dict,
    ) -> None:
        """Test getting quiz when expression is null."""
        difficult_entries = [
            {
                **sample_difficult_data,
                "expression": None,
            }
        ]
        mock_difficult_repository.get_all_with_expressions = AsyncMock(
            return_value=difficult_entries
        )

        result = await quiz_service.get_difficult_quiz()

        assert result.total_count == 0


class TestDifficultService:
    """Tests for DifficultServiceImpl."""

    @pytest.fixture
    def mock_difficult_repository(self) -> MagicMock:
        """Create a mock difficult repository."""
        return MagicMock(spec=DifficultRepository)

    @pytest.fixture
    def mock_expression_repository(self) -> MagicMock:
        """Create a mock expression repository."""
        return MagicMock(spec=ExpressionRepository)

    @pytest.fixture
    def difficult_service(
        self,
        mock_difficult_repository: MagicMock,
        mock_expression_repository: MagicMock,
    ) -> DifficultServiceImpl:
        """Create a difficult service with mock repositories."""
        return DifficultServiceImpl(
            difficult_repository=mock_difficult_repository,
            expression_repository=mock_expression_repository,
        )

    async def test_add_difficult_new(
        self,
        difficult_service: DifficultServiceImpl,
        mock_difficult_repository: MagicMock,
        mock_expression_repository: MagicMock,
        sample_difficult_data: dict,
        sample_expression_data: dict,
    ) -> None:
        """Test adding a new difficult expression."""
        mock_difficult_repository.get_by_expression_id = AsyncMock(return_value=None)
        mock_difficult_repository.create = AsyncMock(return_value=sample_difficult_data)
        mock_expression_repository.get_by_id = AsyncMock(
            return_value=sample_expression_data
        )

        data = DifficultCreate(expression_id="expr-123")
        result = await difficult_service.add_difficult(data)

        assert result.id == sample_difficult_data["id"]
        assert result.wrong_count == 1
        assert result.expression is not None
        mock_difficult_repository.create.assert_called_once()

    async def test_add_difficult_existing(
        self,
        difficult_service: DifficultServiceImpl,
        mock_difficult_repository: MagicMock,
        mock_expression_repository: MagicMock,
        sample_difficult_data: dict,
        sample_expression_data: dict,
    ) -> None:
        """Test adding an existing difficult expression increments count."""
        existing = {**sample_difficult_data, "wrong_count": 2}
        updated = {**sample_difficult_data, "wrong_count": 3}

        mock_difficult_repository.get_by_expression_id = AsyncMock(
            return_value=existing
        )
        mock_difficult_repository.increment_wrong_count = AsyncMock(
            return_value=updated
        )
        mock_expression_repository.get_by_id = AsyncMock(
            return_value=sample_expression_data
        )

        data = DifficultCreate(expression_id="expr-123")
        result = await difficult_service.add_difficult(data)

        assert result.wrong_count == 3
        mock_difficult_repository.increment_wrong_count.assert_called_once()

    async def test_remove_difficult(
        self,
        difficult_service: DifficultServiceImpl,
        mock_difficult_repository: MagicMock,
    ) -> None:
        """Test removing a difficult expression."""
        mock_difficult_repository.delete_by_expression_id = AsyncMock(return_value=True)

        result = await difficult_service.remove_difficult("expr-123")

        assert result is True
        mock_difficult_repository.delete_by_expression_id.assert_called_once_with(
            "expr-123"
        )

    async def test_remove_difficult_not_found(
        self,
        difficult_service: DifficultServiceImpl,
        mock_difficult_repository: MagicMock,
    ) -> None:
        """Test removing a difficult expression that doesn't exist."""
        mock_difficult_repository.delete_by_expression_id = AsyncMock(
            return_value=False
        )

        result = await difficult_service.remove_difficult("nonexistent")

        assert result is False

    async def test_get_all_difficult(
        self,
        difficult_service: DifficultServiceImpl,
        mock_difficult_repository: MagicMock,
        sample_difficult_data: dict,
        sample_expression_data: dict,
    ) -> None:
        """Test getting all difficult expressions."""
        entries = [
            {**sample_difficult_data, "expression": sample_expression_data},
        ]
        mock_difficult_repository.get_all_with_expressions = AsyncMock(
            return_value=entries
        )

        result = await difficult_service.get_all_difficult()

        assert len(result) == 1
        assert result[0].expression is not None

    async def test_get_all_difficult_empty(
        self,
        difficult_service: DifficultServiceImpl,
        mock_difficult_repository: MagicMock,
    ) -> None:
        """Test getting all difficult expressions when empty."""
        mock_difficult_repository.get_all_with_expressions = AsyncMock(return_value=[])

        result = await difficult_service.get_all_difficult()

        assert len(result) == 0

    async def test_increment_wrong(
        self,
        difficult_service: DifficultServiceImpl,
        mock_difficult_repository: MagicMock,
        mock_expression_repository: MagicMock,
        sample_difficult_data: dict,
        sample_expression_data: dict,
    ) -> None:
        """Test incrementing wrong count."""
        updated = {**sample_difficult_data, "wrong_count": 2}
        mock_difficult_repository.increment_wrong_count = AsyncMock(
            return_value=updated
        )
        mock_expression_repository.get_by_id = AsyncMock(
            return_value=sample_expression_data
        )

        result = await difficult_service.increment_wrong("expr-123")

        assert result is not None
        assert result.wrong_count == 2

    async def test_increment_wrong_not_found(
        self,
        difficult_service: DifficultServiceImpl,
        mock_difficult_repository: MagicMock,
    ) -> None:
        """Test incrementing wrong count for nonexistent entry."""
        mock_difficult_repository.increment_wrong_count = AsyncMock(return_value=None)

        result = await difficult_service.increment_wrong("nonexistent")

        assert result is None
