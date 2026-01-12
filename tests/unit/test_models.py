"""Unit tests for Pydantic models."""

from datetime import datetime

import pytest
from pydantic import ValidationError

from app.models import (
    DifficultCreate,
    DifficultResponse,
    ExpressionBatchCreate,
    ExpressionCreate,
    ExpressionResponse,
    LessonCreate,
    LessonResponse,
    LessonUpdate,
    LessonWithExpressions,
    QuizData,
    QuizExpression,
)


class TestLessonCreate:
    """Tests for LessonCreate model."""

    def test_valid_lesson_create(self) -> None:
        """Test creating a valid lesson."""
        lesson = LessonCreate(name="Test Lesson")
        assert lesson.name == "Test Lesson"
        assert lesson.audio_file_name is None

    def test_lesson_create_with_audio(self) -> None:
        """Test creating a lesson with audio file."""
        lesson = LessonCreate(name="Test Lesson", audio_file_name="audio.mp3")
        assert lesson.name == "Test Lesson"
        assert lesson.audio_file_name == "audio.mp3"

    def test_lesson_create_empty_name_fails(self) -> None:
        """Test that empty name raises validation error."""
        with pytest.raises(ValidationError) as exc_info:
            LessonCreate(name="")
        errors = exc_info.value.errors()
        assert len(errors) == 1
        assert errors[0]["type"] == "string_too_short"

    def test_lesson_create_name_too_long_fails(self) -> None:
        """Test that name exceeding max length raises validation error."""
        long_name = "a" * 256
        with pytest.raises(ValidationError) as exc_info:
            LessonCreate(name=long_name)
        errors = exc_info.value.errors()
        assert len(errors) == 1
        assert errors[0]["type"] == "string_too_long"

    def test_lesson_create_max_length_name(self) -> None:
        """Test creating a lesson with maximum length name."""
        max_name = "a" * 255
        lesson = LessonCreate(name=max_name)
        assert len(lesson.name) == 255


class TestLessonUpdate:
    """Tests for LessonUpdate model."""

    def test_valid_lesson_update(self) -> None:
        """Test creating a valid lesson update."""
        update = LessonUpdate(name="Updated Name")
        assert update.name == "Updated Name"

    def test_lesson_update_empty_name_fails(self) -> None:
        """Test that empty name raises validation error."""
        with pytest.raises(ValidationError):
            LessonUpdate(name="")


class TestLessonResponse:
    """Tests for LessonResponse model."""

    def test_valid_lesson_response(self) -> None:
        """Test creating a valid lesson response."""
        now = datetime.now()
        response = LessonResponse(
            id="123",
            name="Test Lesson",
            audio_file_name="audio.mp3",
            created_at=now,
            updated_at=now,
        )
        assert response.id == "123"
        assert response.name == "Test Lesson"
        assert response.audio_file_name == "audio.mp3"

    def test_lesson_response_null_audio(self) -> None:
        """Test lesson response with null audio file."""
        now = datetime.now()
        response = LessonResponse(
            id="123",
            name="Test Lesson",
            audio_file_name=None,
            created_at=now,
            updated_at=now,
        )
        assert response.audio_file_name is None


class TestLessonWithExpressions:
    """Tests for LessonWithExpressions model."""

    def test_lesson_with_expressions_empty(self) -> None:
        """Test lesson with empty expressions list."""
        now = datetime.now()
        lesson = LessonWithExpressions(
            id="123",
            name="Test Lesson",
            audio_file_name=None,
            created_at=now,
            updated_at=now,
            expressions=[],
        )
        assert len(lesson.expressions) == 0

    def test_lesson_with_expressions(self) -> None:
        """Test lesson with expressions."""
        now = datetime.now()
        expr = ExpressionResponse(
            id="expr1",
            lesson_id="123",
            japanese="こんにちは",
            korean="안녕하세요",
            reading="konnichiwa",
            notes="greeting",
            created_at=now,
        )
        lesson = LessonWithExpressions(
            id="123",
            name="Test Lesson",
            audio_file_name=None,
            created_at=now,
            updated_at=now,
            expressions=[expr],
        )
        assert len(lesson.expressions) == 1
        assert lesson.expressions[0].japanese == "こんにちは"


class TestExpressionCreate:
    """Tests for ExpressionCreate model."""

    def test_valid_expression_create(self) -> None:
        """Test creating a valid expression."""
        expr = ExpressionCreate(
            japanese="こんにちは",
            korean="안녕하세요",
        )
        assert expr.japanese == "こんにちは"
        assert expr.korean == "안녕하세요"
        assert expr.reading is None
        assert expr.notes is None

    def test_expression_create_with_optional_fields(self) -> None:
        """Test creating expression with all fields."""
        expr = ExpressionCreate(
            japanese="こんにちは",
            korean="안녕하세요",
            reading="konnichiwa",
            notes="Common greeting",
        )
        assert expr.reading == "konnichiwa"
        assert expr.notes == "Common greeting"

    def test_expression_create_missing_required_fails(self) -> None:
        """Test that missing required fields raises error."""
        with pytest.raises(ValidationError):
            ExpressionCreate(japanese="こんにちは")


class TestExpressionBatchCreate:
    """Tests for ExpressionBatchCreate model."""

    def test_valid_batch_create(self) -> None:
        """Test creating a valid batch."""
        expr1 = ExpressionCreate(japanese="こんにちは", korean="안녕하세요")
        expr2 = ExpressionCreate(japanese="さようなら", korean="안녕히 가세요")
        batch = ExpressionBatchCreate(
            lesson_id="lesson1",
            expressions=[expr1, expr2],
        )
        assert batch.lesson_id == "lesson1"
        assert len(batch.expressions) == 2

    def test_batch_create_empty_expressions(self) -> None:
        """Test batch create with empty expressions list."""
        batch = ExpressionBatchCreate(
            lesson_id="lesson1",
            expressions=[],
        )
        assert len(batch.expressions) == 0


class TestExpressionResponse:
    """Tests for ExpressionResponse model."""

    def test_valid_expression_response(self) -> None:
        """Test creating a valid expression response."""
        now = datetime.now()
        response = ExpressionResponse(
            id="expr1",
            lesson_id="lesson1",
            japanese="こんにちは",
            korean="안녕하세요",
            reading="konnichiwa",
            notes="greeting",
            created_at=now,
        )
        assert response.id == "expr1"
        assert response.lesson_id == "lesson1"


class TestDifficultCreate:
    """Tests for DifficultCreate model."""

    def test_valid_difficult_create(self) -> None:
        """Test creating a valid difficult entry."""
        difficult = DifficultCreate(expression_id="expr1")
        assert difficult.expression_id == "expr1"


class TestDifficultResponse:
    """Tests for DifficultResponse model."""

    def test_valid_difficult_response(self) -> None:
        """Test creating a valid difficult response."""
        now = datetime.now()
        response = DifficultResponse(
            id="diff1",
            expression_id="expr1",
            wrong_count=3,
            created_at=now,
            updated_at=now,
        )
        assert response.id == "diff1"
        assert response.wrong_count == 3
        assert response.expression is None

    def test_difficult_response_with_expression(self) -> None:
        """Test difficult response with expression data."""
        now = datetime.now()
        expr = ExpressionResponse(
            id="expr1",
            lesson_id="lesson1",
            japanese="こんにちは",
            korean="안녕하세요",
            reading=None,
            notes=None,
            created_at=now,
        )
        response = DifficultResponse(
            id="diff1",
            expression_id="expr1",
            wrong_count=3,
            created_at=now,
            updated_at=now,
            expression=expr,
        )
        assert response.expression is not None
        assert response.expression.japanese == "こんにちは"


class TestQuizExpression:
    """Tests for QuizExpression model."""

    def test_valid_quiz_expression(self) -> None:
        """Test creating a valid quiz expression."""
        quiz_expr = QuizExpression(
            id="expr1",
            japanese="こんにちは",
            korean="안녕하세요",
        )
        assert quiz_expr.id == "expr1"
        assert quiz_expr.reading is None

    def test_quiz_expression_with_reading(self) -> None:
        """Test quiz expression with reading."""
        quiz_expr = QuizExpression(
            id="expr1",
            japanese="こんにちは",
            korean="안녕하세요",
            reading="konnichiwa",
        )
        assert quiz_expr.reading == "konnichiwa"


class TestQuizData:
    """Tests for QuizData model."""

    def test_valid_quiz_data(self) -> None:
        """Test creating valid quiz data."""
        expr1 = QuizExpression(id="1", japanese="あ", korean="아")
        expr2 = QuizExpression(id="2", japanese="い", korean="이")
        quiz = QuizData(expressions=[expr1, expr2], total_count=2)
        assert len(quiz.expressions) == 2
        assert quiz.total_count == 2

    def test_empty_quiz_data(self) -> None:
        """Test quiz data with no expressions."""
        quiz = QuizData(expressions=[], total_count=0)
        assert len(quiz.expressions) == 0
        assert quiz.total_count == 0
