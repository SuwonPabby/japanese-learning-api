"""Difficult expression API endpoints."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status

from app.core.container import get_difficult_service
from app.models import DifficultCreate, DifficultResponse
from app.services.interfaces import DifficultService

router = APIRouter()


@router.post(
    "",
    response_model=DifficultResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Add expression to difficult list",
)
async def add_difficult(
    data: DifficultCreate,
    service: Annotated[DifficultService, Depends(get_difficult_service)],
) -> DifficultResponse:
    """Add an expression to the difficult list.

    If the expression already exists, its wrong count will be incremented.

    Args:
        data: Difficult creation data.
        service: Difficult service instance.

    Returns:
        Created or updated difficult entry.
    """
    return await service.add_difficult(data)


@router.delete(
    "/{expression_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Remove expression from difficult list",
)
async def remove_difficult(
    expression_id: str,
    service: Annotated[DifficultService, Depends(get_difficult_service)],
) -> None:
    """Remove an expression from the difficult list.

    Args:
        expression_id: The expression ID to remove.
        service: Difficult service instance.

    Raises:
        HTTPException: If expression not found in difficult list.
    """
    removed = await service.remove_difficult(expression_id)
    if not removed:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Expression with id '{expression_id}' not found in difficult list",
        )


@router.get(
    "",
    response_model=list[DifficultResponse],
    summary="Get all difficult expressions",
)
async def get_difficult_list(
    service: Annotated[DifficultService, Depends(get_difficult_service)],
) -> list[DifficultResponse]:
    """Get all expressions in the difficult list.

    Args:
        service: Difficult service instance.

    Returns:
        List of difficult expressions with expression data.
    """
    return await service.get_all_difficult()
