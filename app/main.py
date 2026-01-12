"""FastAPI application entry point."""

from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.router import api_router
from app.core.config import get_settings


@asynccontextmanager
async def lifespan(_app: FastAPI) -> AsyncGenerator[None, None]:
    """Application lifespan context manager.

    Handles startup and shutdown events.
    """
    # Startup
    settings = get_settings()
    if settings.DEBUG:
        print(f"Starting {settings.APP_NAME} v{settings.APP_VERSION}")
        print(f"Supabase configured: {settings.is_supabase_configured}")
        print(f"Gemini configured: {settings.is_gemini_configured}")

    yield

    # Shutdown
    if settings.DEBUG:
        print("Shutting down application...")


def create_app() -> FastAPI:
    """Create and configure the FastAPI application.

    Returns:
        FastAPI: Configured FastAPI application instance.
    """
    settings = get_settings()

    app = FastAPI(
        title=settings.APP_NAME,
        version=settings.APP_VERSION,
        debug=settings.DEBUG,
        lifespan=lifespan,
    )

    # CORS middleware - allow all origins for personal project
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.CORS_ORIGINS,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Health check endpoint
    @app.get("/health", tags=["Health"])
    async def health_check() -> dict[str, str]:
        """Health check endpoint.

        Returns:
            dict: Health status response.
        """
        return {
            "status": "healthy",
            "version": settings.APP_VERSION,
        }

    # Include API routers
    app.include_router(api_router, prefix="/api/v1")

    return app


# Application instance
app = create_app()
