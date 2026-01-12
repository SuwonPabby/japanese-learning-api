"""Health check endpoints for monitoring application status."""

from datetime import datetime, timezone

import structlog
from fastapi import APIRouter

from app.core.config import get_settings

router = APIRouter(tags=["Health"])
logger = structlog.get_logger(__name__)


async def check_database() -> dict:
    """Check database connectivity.

    Returns:
        Dictionary with database health status.
    """
    settings = get_settings()

    if not settings.is_supabase_configured:
        return {
            "status": "unconfigured",
            "message": "Supabase credentials not configured",
        }

    try:
        # Import here to avoid circular imports and allow graceful failure
        from supabase import acreate_client

        client = await acreate_client(settings.SUPABASE_URL, settings.SUPABASE_KEY)
        # Simple query to check connectivity
        await client.table("lessons").select("id").limit(1).execute()

        return {
            "status": "healthy",
            "message": "Database connection successful",
        }
    except Exception as e:
        logger.error("Database health check failed", error=str(e))
        return {
            "status": "unhealthy",
            "message": f"Database connection failed: {str(e)}",
        }


async def check_gemini() -> dict:
    """Check Gemini API connectivity.

    Returns:
        Dictionary with Gemini API health status.
    """
    settings = get_settings()

    if not settings.is_gemini_configured:
        return {
            "status": "unconfigured",
            "message": "Gemini API key not configured",
        }

    try:
        # Import here to avoid circular imports and allow graceful failure
        from google import genai

        client = genai.Client(api_key=settings.GEMINI_API_KEY)
        # List models to verify API key validity
        list(client.models.list())

        return {
            "status": "healthy",
            "message": "Gemini API connection successful",
        }
    except Exception as e:
        logger.error("Gemini health check failed", error=str(e))
        return {
            "status": "unhealthy",
            "message": f"Gemini API connection failed: {str(e)}",
        }


@router.get("/health")
async def health_check() -> dict:
    """Basic health check endpoint.

    Returns:
        Simple health status response.
    """
    settings = get_settings()
    return {
        "status": "healthy",
        "version": settings.APP_VERSION,
    }


@router.get("/health/detailed")
async def detailed_health_check() -> dict:
    """Detailed health check with service status.

    Checks connectivity to all external services and returns
    comprehensive health information.

    Returns:
        Detailed health status including all service statuses.
    """
    settings = get_settings()

    # Check all services
    db_status = await check_database()
    gemini_status = await check_gemini()

    # Determine overall status
    service_statuses = [db_status["status"], gemini_status["status"]]

    if all(s == "healthy" for s in service_statuses):
        overall_status = "healthy"
    elif any(s == "unhealthy" for s in service_statuses):
        overall_status = "degraded"
    else:
        overall_status = "partial"

    return {
        "status": overall_status,
        "version": settings.APP_VERSION,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "services": {
            "database": db_status,
            "gemini": gemini_status,
        },
        "environment": {
            "debug": settings.DEBUG,
            "supabase_configured": settings.is_supabase_configured,
            "gemini_configured": settings.is_gemini_configured,
        },
    }


@router.get("/health/ready")
async def readiness_check() -> dict:
    """Kubernetes readiness probe endpoint.

    Returns:
        Readiness status for container orchestration.
    """
    settings = get_settings()

    # For readiness, we require database to be available
    db_status = await check_database()

    if db_status["status"] == "healthy":
        return {
            "status": "ready",
            "version": settings.APP_VERSION,
        }

    return {
        "status": "not_ready",
        "reason": db_status["message"],
    }


@router.get("/health/live")
async def liveness_check() -> dict:
    """Kubernetes liveness probe endpoint.

    Returns:
        Liveness status indicating the application is running.
    """
    settings = get_settings()
    return {
        "status": "alive",
        "version": settings.APP_VERSION,
    }
