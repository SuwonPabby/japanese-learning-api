"""Repository implementations.

Repositories handle data persistence and retrieval,
abstracting the underlying data source (Supabase, etc.).

Each repository should implement an interface from the interfaces module.
"""

from app.repositories.implementations.supabase import (
    SupabaseDifficultRepository,
    SupabaseExpressionRepository,
    SupabaseLessonRepository,
)
from app.repositories.interfaces import (
    BaseRepository,
    DifficultRepository,
    ExpressionRepository,
    LessonRepository,
)

__all__ = [
    # Interfaces
    "BaseRepository",
    "LessonRepository",
    "ExpressionRepository",
    "DifficultRepository",
    # Implementations
    "SupabaseLessonRepository",
    "SupabaseExpressionRepository",
    "SupabaseDifficultRepository",
]
