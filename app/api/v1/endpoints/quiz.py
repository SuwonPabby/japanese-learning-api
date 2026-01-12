"""Quiz API endpoints."""

from typing import Annotated

from fastapi import APIRouter, Depends, Query

from app.core.container import get_quiz_service
from app.models import QuizData
from app.services.interfaces import QuizService

router = APIRouter()


@router.get(
    "/lesson/{lesson_id}",
    response_model=QuizData,
    summary="Get quiz data for a lesson",
)
async def get_lesson_quiz(
    lesson_id: str,
    service: Annotated[QuizService, Depends(get_quiz_service)],
) -> QuizData:
    """Get quiz data for a specific lesson.

    Args:
        lesson_id: The lesson ID.
        service: Quiz service instance.

    Returns:
        Quiz data with expressions from the lesson.
    """
    return await service.get_lesson_quiz(lesson_id)


@router.get(
    "/all",
    response_model=QuizData,
    summary="Get quiz data from all expressions",
)
async def get_all_quiz(
    service: Annotated[QuizService, Depends(get_quiz_service)],
    limit: int = Query(
        default=20, ge=1, le=100, description="Maximum number of expressions"
    ),
) -> QuizData:
    """Get quiz data from all expressions.

    Args:
        service: Quiz service instance.
        limit: Maximum number of expressions to return.

    Returns:
        Quiz data with random expressions.
    """
    return await service.get_all_quiz(limit)


@router.get(
    "/difficult",
    response_model=QuizData,
    summary="Get quiz data from difficult expressions",
)
async def get_difficult_quiz(
    service: Annotated[QuizService, Depends(get_quiz_service)],
) -> QuizData:
    """Get quiz data from difficult expressions.

    Args:
        service: Quiz service instance.

    Returns:
        Quiz data with difficult expressions.
    """
    return await service.get_difficult_quiz()
