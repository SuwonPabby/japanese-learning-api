"""Lesson Pydantic models for API request/response validation."""

from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING

from pydantic import BaseModel, Field

if TYPE_CHECKING:
    from app.models.expression import ExpressionResponse


class LessonCreate(BaseModel):
    """Schema for creating a new lesson."""

    name: str = Field(..., min_length=1, max_length=255)
    audio_file_name: str | None = None


class LessonUpdate(BaseModel):
    """Schema for updating a lesson."""

    name: str = Field(..., min_length=1, max_length=255)


class LessonResponse(BaseModel):
    """Schema for lesson response."""

    id: str
    name: str
    audio_file_name: str | None
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class LessonWithExpressions(LessonResponse):
    """Schema for lesson response with expressions."""

    expressions: list[ExpressionResponse] = []


# Update forward references
from app.models.expression import ExpressionResponse  # noqa: E402

LessonWithExpressions.model_rebuild()
