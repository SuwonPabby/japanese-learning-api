"""Difficult expression Pydantic models for API request/response validation."""

from datetime import datetime

from pydantic import BaseModel

from app.models.expression import ExpressionResponse


class DifficultCreate(BaseModel):
    """Schema for creating a difficult expression entry."""

    expression_id: str


class DifficultResponse(BaseModel):
    """Schema for difficult expression response."""

    id: str
    expression_id: str
    wrong_count: int
    created_at: datetime
    updated_at: datetime
    expression: ExpressionResponse | None = None

    model_config = {"from_attributes": True}
