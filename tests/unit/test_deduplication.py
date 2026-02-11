"""Unit tests for deduplication utilities."""

import pytest

from app.models import ExpressionCreate
from app.utils.deduplication import deduplicate_expressions


class TestDeduplicateExpressions:
    """Tests for deduplicate_expressions function."""

    def test_empty_lists(self) -> None:
        """Test deduplication with empty input."""
        result = deduplicate_expressions([])
        assert result == []

    def test_empty_nested_lists(self) -> None:
        """Test deduplication with empty nested lists."""
        result = deduplicate_expressions([[], [], []])
        assert result == []

    def test_single_list_no_duplicates(self) -> None:
        """Test single list without duplicates."""
        expressions = [
            ExpressionCreate(japanese="こんにちは", korean="안녕하세요"),
            ExpressionCreate(japanese="さようなら", korean="안녕히 가세요"),
        ]
        result = deduplicate_expressions([expressions])

        assert len(result) == 2
        assert result[0].japanese == "こんにちは"
        assert result[1].japanese == "さようなら"

    def test_single_list_with_duplicates(self) -> None:
        """Test single list with duplicates."""
        expressions = [
            ExpressionCreate(japanese="こんにちは", korean="안녕하세요"),
            ExpressionCreate(japanese="こんにちは", korean="다른 번역"),  # duplicate
            ExpressionCreate(japanese="さようなら", korean="안녕히 가세요"),
        ]
        result = deduplicate_expressions([expressions])

        assert len(result) == 2
        assert result[0].japanese == "こんにちは"
        assert result[0].korean == "안녕하세요"  # First occurrence kept
        assert result[1].japanese == "さようなら"

    def test_multiple_lists_with_duplicates(self) -> None:
        """Test multiple lists with cross-list duplicates."""
        list1 = [
            ExpressionCreate(japanese="こんにちは", korean="안녕하세요"),
            ExpressionCreate(japanese="ありがとう", korean="감사합니다"),
        ]
        list2 = [
            ExpressionCreate(japanese="こんにちは", korean="다른 번역"),  # duplicate
            ExpressionCreate(japanese="さようなら", korean="안녕히 가세요"),
        ]
        result = deduplicate_expressions([list1, list2])

        assert len(result) == 3
        assert result[0].japanese == "こんにちは"
        assert result[0].korean == "안녕하세요"  # First from list1
        assert result[1].japanese == "ありがとう"
        assert result[2].japanese == "さようなら"

    def test_whitespace_normalization(self) -> None:
        """Test that whitespace in Japanese text is stripped for comparison."""
        list1 = [
            ExpressionCreate(japanese="  こんにちは  ", korean="안녕하세요"),
        ]
        list2 = [
            ExpressionCreate(japanese="こんにちは", korean="다른 번역"),  # same after strip
        ]
        result = deduplicate_expressions([list1, list2])

        assert len(result) == 1
        assert result[0].korean == "안녕하세요"  # First occurrence kept

    def test_empty_japanese_text_ignored(self) -> None:
        """Test that expressions with empty Japanese text are ignored."""
        expressions = [
            ExpressionCreate(japanese="", korean="빈 일본어"),
            ExpressionCreate(japanese="   ", korean="공백만"),  # whitespace only
            ExpressionCreate(japanese="こんにちは", korean="안녕하세요"),
        ]
        result = deduplicate_expressions([expressions])

        assert len(result) == 1
        assert result[0].japanese == "こんにちは"

    def test_order_preserved(self) -> None:
        """Test that order of first occurrence is preserved."""
        list1 = [
            ExpressionCreate(japanese="A", korean="1"),
            ExpressionCreate(japanese="B", korean="2"),
        ]
        list2 = [
            ExpressionCreate(japanese="C", korean="3"),
            ExpressionCreate(japanese="A", korean="4"),  # duplicate
        ]
        list3 = [
            ExpressionCreate(japanese="D", korean="5"),
            ExpressionCreate(japanese="B", korean="6"),  # duplicate
        ]
        result = deduplicate_expressions([list1, list2, list3])

        assert len(result) == 4
        assert [e.japanese for e in result] == ["A", "B", "C", "D"]

    def test_with_optional_fields(self) -> None:
        """Test deduplication preserves optional fields of first occurrence."""
        list1 = [
            ExpressionCreate(
                japanese="こんにちは",
                korean="안녕하세요",
                reading="konnichiwa",
                notes="인사말",
            ),
        ]
        list2 = [
            ExpressionCreate(
                japanese="こんにちは",
                korean="다른 번역",
                reading="다른 읽기",
                notes="다른 노트",
            ),
        ]
        result = deduplicate_expressions([list1, list2])

        assert len(result) == 1
        assert result[0].reading == "konnichiwa"
        assert result[0].notes == "인사말"

    def test_many_duplicates_across_many_lists(self) -> None:
        """Test deduplication with many lists and many duplicates."""
        # Simulate overlapping chunks with repeated expressions
        lists = []
        for i in range(5):
            chunk_expressions = [
                ExpressionCreate(japanese=f"expr{j}", korean=f"kor{j}")
                for j in range(i, i + 3)
            ]
            lists.append(chunk_expressions)

        result = deduplicate_expressions(lists)

        # Should have unique expressions from 0 to 6 (7 total)
        assert len(result) == 7
        japanese_texts = [e.japanese for e in result]
        expected = [f"expr{i}" for i in range(7)]
        assert japanese_texts == expected

    def test_case_sensitivity(self) -> None:
        """Test that deduplication is case-sensitive for Japanese text."""
        expressions = [
            ExpressionCreate(japanese="HELLO", korean="안녕"),
            ExpressionCreate(japanese="hello", korean="안녕2"),  # different case
        ]
        result = deduplicate_expressions([expressions])

        # Both should be kept as they're different
        assert len(result) == 2
