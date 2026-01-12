"""API v1 router aggregating all endpoint routers."""

from fastapi import APIRouter

from app.api.v1.endpoints import (
    difficult_router,
    expressions_router,
    health_router,
    lessons_router,
    quiz_router,
    stt_router,
)

api_router = APIRouter()

# Include endpoint routers
api_router.include_router(lessons_router, prefix="/lessons", tags=["Lessons"])
api_router.include_router(
    expressions_router, prefix="/expressions", tags=["Expressions"]
)
api_router.include_router(quiz_router, prefix="/quiz", tags=["Quiz"])
api_router.include_router(difficult_router, prefix="/difficult", tags=["Difficult"])
api_router.include_router(stt_router, prefix="/stt", tags=["STT"])
api_router.include_router(health_router)
