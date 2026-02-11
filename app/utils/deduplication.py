"""Deduplication utilities for expression lists."""

from app.models import ExpressionCreate


def deduplicate_expressions(
    expression_lists: list[list[ExpressionCreate]],
) -> list[ExpressionCreate]:
    """Deduplicate expressions from multiple lists based on Japanese text.

    Uses the Japanese field (stripped of whitespace) as the unique key.
    Preserves the first occurrence of each expression.

    Args:
        expression_lists: List of expression lists from different chunks.

    Returns:
        Deduplicated list of expressions, maintaining order of first occurrence.
    """
    seen: set[str] = set()
    result: list[ExpressionCreate] = []

    for expressions in expression_lists:
        for expr in expressions:
            # Normalize Japanese text by stripping whitespace
            key = expr.japanese.strip()

            if key and key not in seen:
                seen.add(key)
                result.append(expr)

    return result
