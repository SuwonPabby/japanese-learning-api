"""Expression API endpoints."""

from typing import Annotated

from fastapi import APIRouter, Depends, status

from app.core.container import get_lesson_service
from app.models import ExpressionBatchCreate, ExpressionResponse
from app.services.interfaces import LessonService

router = APIRouter()


@router.post(
    "/batch",
    response_model=list[ExpressionResponse],
    status_code=status.HTTP_201_CREATED,
    summary="Batch create expressions",
)
async def batch_create_expressions(
    data: ExpressionBatchCreate,
    service: Annotated[LessonService, Depends(get_lesson_service)],
) -> list[ExpressionResponse]:
    """Create multiple expressions for a lesson at once.

    Args:
        data: Batch creation data containing lesson_id and expressions.
        service: Lesson service instance.

    Returns:
        List of created expressions.
    """
    return await service.batch_create_expressions(data)
