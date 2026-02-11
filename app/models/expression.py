"""Expression Pydantic models for API request/response validation."""

from datetime import datetime

from pydantic import BaseModel


class ExpressionCreate(BaseModel):
    """Schema for creating a new expression."""

    japanese: str
    korean: str
    reading: str | None = None
    notes: str | None = None
    furigana_html: str | None = None


class ExpressionBatchCreate(BaseModel):
    """Schema for batch creating expressions."""

    lesson_id: str
    expressions: list[ExpressionCreate]


class ExpressionResponse(BaseModel):
    """Schema for expression response."""

    id: str
    lesson_id: str
    japanese: str
    korean: str
    reading: str | None
    notes: str | None
    furigana_html: str | None = None
    created_at: datetime

    model_config = {"from_attributes": True}
