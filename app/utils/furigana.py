"""Furigana generation utility using MeCab/fugashi."""

import re
import unicodedata

import fugashi


# Initialize MeCab tagger with unidic-lite
_tagger = fugashi.Tagger()


def is_kanji(char: str) -> bool:
    """Check if a character is kanji.

    Args:
        char: Single character to check.

    Returns:
        True if the character is kanji.
    """
    return unicodedata.name(char, "").startswith("CJK UNIFIED IDEOGRAPH")


def is_hiragana(char: str) -> bool:
    """Check if a character is hiragana.

    Args:
        char: Single character to check.

    Returns:
        True if the character is hiragana.
    """
    return "\u3040" <= char <= "\u309f"


def is_katakana(char: str) -> bool:
    """Check if a character is katakana.

    Args:
        char: Single character to check.

    Returns:
        True if the character is katakana.
    """
    return "\u30a0" <= char <= "\u30ff"


def katakana_to_hiragana(text: str) -> str:
    """Convert katakana to hiragana.

    Args:
        text: Text containing katakana.

    Returns:
        Text with katakana converted to hiragana.
    """
    result = []
    for char in text:
        if is_katakana(char):
            # Katakana to hiragana: subtract 0x60
            result.append(chr(ord(char) - 0x60))
        else:
            result.append(char)
    return "".join(result)


def generate_furigana_html(text: str) -> str:
    """Generate HTML with ruby tags for furigana.

    Args:
        text: Japanese text to annotate with furigana.

    Returns:
        HTML string with ruby tags for kanji readings.

    Example:
        "食べる" -> "<ruby>食<rt>た</rt></ruby>べる"
    """
    if not text:
        return ""

    result = []

    # Parse with MeCab
    words = _tagger(text)

    for word in words:
        surface = word.surface  # Original text

        # Get reading (in katakana)
        # unidic-lite provides reading in feature[6] or use kana field
        try:
            reading = word.feature.kana
            if reading:
                reading = katakana_to_hiragana(reading)
            else:
                reading = None
        except (AttributeError, IndexError):
            reading = None

        # Check if the word contains kanji
        has_kanji = any(is_kanji(c) for c in surface)

        if has_kanji and reading:
            # Generate ruby markup for words with kanji
            result.append(_generate_ruby_for_word(surface, reading))
        else:
            # No kanji or no reading, just add the text
            result.append(surface)

    return "".join(result)


def _generate_ruby_for_word(surface: str, reading: str) -> str:
    """Generate ruby markup for a single word.

    Handles mixed kanji-hiragana words like "食べる" -> "<ruby>食<rt>た</rt></ruby>べる"

    Args:
        surface: Original word text.
        reading: Full reading in hiragana.

    Returns:
        HTML string with ruby tags.
    """
    # If the surface is all kanji, simple case
    if all(is_kanji(c) for c in surface):
        return f"<ruby>{surface}<rt>{reading}</rt></ruby>"

    # Mixed kanji and kana - need to match up readings
    # Strategy: Find kana portions in surface and match with reading
    result = []
    surface_idx = 0
    reading_idx = 0

    while surface_idx < len(surface):
        char = surface[surface_idx]

        if is_kanji(char):
            # Find consecutive kanji
            kanji_start = surface_idx
            while surface_idx < len(surface) and is_kanji(surface[surface_idx]):
                surface_idx += 1
            kanji_text = surface[kanji_start:surface_idx]

            # Find where the next kana in surface appears in reading
            if surface_idx < len(surface):
                next_kana = surface[surface_idx]
                # Find this kana in the remaining reading
                kana_pos = reading.find(next_kana, reading_idx)
                if kana_pos != -1:
                    kanji_reading = reading[reading_idx:kana_pos]
                    reading_idx = kana_pos
                else:
                    # Fallback: use remaining reading
                    kanji_reading = reading[reading_idx:]
                    reading_idx = len(reading)
            else:
                # End of surface, use remaining reading
                kanji_reading = reading[reading_idx:]
                reading_idx = len(reading)

            result.append(f"<ruby>{kanji_text}<rt>{kanji_reading}</rt></ruby>")
        else:
            # Hiragana or katakana - add as-is and advance reading
            result.append(char)
            surface_idx += 1
            # Try to advance reading index
            if reading_idx < len(reading):
                # Match the character in reading
                char_hira = katakana_to_hiragana(char) if is_katakana(char) else char
                if reading_idx < len(reading) and reading[reading_idx] == char_hira:
                    reading_idx += 1

    return "".join(result)


def text_to_furigana_data(text: str) -> list[dict]:
    """Convert text to structured furigana data.

    Args:
        text: Japanese text to analyze.

    Returns:
        List of segments with text and optional reading.

    Example:
        "食べる" -> [
            {"text": "食", "reading": "た"},
            {"text": "べる", "reading": null}
        ]
    """
    if not text:
        return []

    result = []
    words = _tagger(text)

    for word in words:
        surface = word.surface

        try:
            reading = word.feature.kana
            if reading:
                reading = katakana_to_hiragana(reading)
            else:
                reading = None
        except (AttributeError, IndexError):
            reading = None

        has_kanji = any(is_kanji(c) for c in surface)

        if has_kanji and reading:
            # Break down into segments
            segments = _segment_word(surface, reading)
            result.extend(segments)
        else:
            result.append({"text": surface, "reading": None})

    return result


def _segment_word(surface: str, reading: str) -> list[dict]:
    """Segment a word into kanji and kana parts with readings.

    Args:
        surface: Original word.
        reading: Full reading in hiragana.

    Returns:
        List of segments.
    """
    segments = []
    surface_idx = 0
    reading_idx = 0

    while surface_idx < len(surface):
        char = surface[surface_idx]

        if is_kanji(char):
            # Find consecutive kanji
            kanji_start = surface_idx
            while surface_idx < len(surface) and is_kanji(surface[surface_idx]):
                surface_idx += 1
            kanji_text = surface[kanji_start:surface_idx]

            # Find reading for this kanji portion
            if surface_idx < len(surface):
                next_kana = surface[surface_idx]
                next_kana_hira = katakana_to_hiragana(next_kana) if is_katakana(next_kana) else next_kana
                kana_pos = reading.find(next_kana_hira, reading_idx)
                if kana_pos != -1:
                    kanji_reading = reading[reading_idx:kana_pos]
                    reading_idx = kana_pos
                else:
                    kanji_reading = reading[reading_idx:]
                    reading_idx = len(reading)
            else:
                kanji_reading = reading[reading_idx:]
                reading_idx = len(reading)

            segments.append({"text": kanji_text, "reading": kanji_reading})
        else:
            # Kana - collect consecutive kana
            kana_start = surface_idx
            while surface_idx < len(surface) and not is_kanji(surface[surface_idx]):
                surface_idx += 1
            kana_text = surface[kana_start:surface_idx]
            segments.append({"text": kana_text, "reading": None})

            # Advance reading index
            kana_hira = katakana_to_hiragana(kana_text)
            reading_idx += len(kana_hira)

    return segments
