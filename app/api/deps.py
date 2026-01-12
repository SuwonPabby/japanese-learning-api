"""API dependencies for dependency injection.

This module provides FastAPI dependencies that inject services
following the Dependency Inversion Principle.
"""

from typing import Annotated

from fastapi import Depends

from app.core.config import Settings, get_settings

__all__ = ["Settings", "SettingsDep", "get_settings"]


# Type alias for settings dependency
SettingsDep = Annotated[Settings, Depends(get_settings)]


# Future service dependencies will be added here following this pattern:
#
# async def get_supabase_client(settings: SettingsDep) -> SupabaseClient:
#     """Get Supabase client instance."""
#     return create_client(settings.SUPABASE_URL, settings.SUPABASE_KEY)
#
# SupabaseClientDep = Annotated[SupabaseClient, Depends(get_supabase_client)]
