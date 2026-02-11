"""Quiz Pydantic models for API request/response validation."""

from pydantic import BaseModel


class QuizExpression(BaseModel):
    """Schema for quiz expression data."""

    id: str
    japanese: str
    korean: str
    reading: str | None = None
    furigana_html: str | None = None


class QuizData(BaseModel):
    """Schema for quiz data response."""

    expressions: list[QuizExpression]
    total_count: int
