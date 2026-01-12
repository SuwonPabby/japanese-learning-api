"""Lesson API endpoints."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status

from app.core.container import get_lesson_service
from app.models import (
    ExpressionResponse,
    LessonCreate,
    LessonResponse,
    LessonUpdate,
    LessonWithExpressions,
)
from app.services.interfaces import LessonService

router = APIRouter()


@router.post(
    "",
    response_model=LessonResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new lesson",
)
async def create_lesson(
    data: LessonCreate,
    service: Annotated[LessonService, Depends(get_lesson_service)],
) -> LessonResponse:
    """Create a new lesson.

    Args:
        data: Lesson creation data.
        service: Lesson service instance.

    Returns:
        Created lesson.
    """
    return await service.create_lesson(data)


@router.get(
    "",
    response_model=list[LessonResponse],
    summary="Get all lessons",
)
async def get_lessons(
    service: Annotated[LessonService, Depends(get_lesson_service)],
) -> list[LessonResponse]:
    """Get all lessons.

    Args:
        service: Lesson service instance.

    Returns:
        List of all lessons.
    """
    return await service.get_all_lessons()


@router.get(
    "/{lesson_id}",
    response_model=LessonWithExpressions,
    summary="Get a lesson with expressions",
)
async def get_lesson(
    lesson_id: str,
    service: Annotated[LessonService, Depends(get_lesson_service)],
) -> LessonWithExpressions:
    """Get a lesson with its expressions.

    Args:
        lesson_id: The lesson ID.
        service: Lesson service instance.

    Returns:
        Lesson with expressions.

    Raises:
        HTTPException: If lesson not found.
    """
    lesson = await service.get_lesson(lesson_id)
    if not lesson:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Lesson with id '{lesson_id}' not found",
        )
    return lesson


@router.put(
    "/{lesson_id}",
    response_model=LessonResponse,
    summary="Update a lesson",
)
async def update_lesson(
    lesson_id: str,
    data: LessonUpdate,
    service: Annotated[LessonService, Depends(get_lesson_service)],
) -> LessonResponse:
    """Update a lesson.

    Args:
        lesson_id: The lesson ID.
        data: Updated lesson data.
        service: Lesson service instance.

    Returns:
        Updated lesson.

    Raises:
        HTTPException: If lesson not found.
    """
    lesson = await service.update_lesson(lesson_id, data)
    if not lesson:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Lesson with id '{lesson_id}' not found",
        )
    return lesson


@router.delete(
    "/{lesson_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete a lesson",
)
async def delete_lesson(
    lesson_id: str,
    service: Annotated[LessonService, Depends(get_lesson_service)],
) -> None:
    """Delete a lesson.

    Args:
        lesson_id: The lesson ID.
        service: Lesson service instance.

    Raises:
        HTTPException: If lesson not found.
    """
    deleted = await service.delete_lesson(lesson_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Lesson with id '{lesson_id}' not found",
        )


@router.get(
    "/{lesson_id}/expressions",
    response_model=list[ExpressionResponse],
    summary="Get expressions for a lesson",
)
async def get_lesson_expressions(
    lesson_id: str,
    service: Annotated[LessonService, Depends(get_lesson_service)],
) -> list[ExpressionResponse]:
    """Get all expressions for a specific lesson.

    Args:
        lesson_id: The lesson ID.
        service: Lesson service instance.

    Returns:
        List of expressions.
    """
    return await service.get_lesson_expressions(lesson_id)
