"""STT (Speech-to-Text) service interface."""

from abc import ABC, abstractmethod

from app.models import ExpressionCreate


class STTService(ABC):
    """Service interface for Speech-to-Text operations."""

    @abstractmethod
    async def process_audio(
        self, audio_content: bytes, filename: str
    ) -> list[ExpressionCreate]:
        """Process audio file and extract Japanese expressions.

        Args:
            audio_content: Audio file content as bytes.
            filename: Original filename for mime type detection.

        Returns:
            List of extracted expressions.
        """
        ...
