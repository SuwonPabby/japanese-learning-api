"""Audio processing utilities for chunking long audio files."""

import io
import mimetypes
from dataclasses import dataclass

from pydub import AudioSegment


@dataclass
class AudioChunk:
    """Represents a chunk of audio data with metadata."""

    data: bytes
    index: int
    start_ms: int
    end_ms: int
    mime_type: str


class AudioChunker:
    """Splits audio files into overlapping chunks for parallel processing."""

    DEFAULT_CHUNK_DURATION_MS = 600_000  # 10 minutes
    DEFAULT_OVERLAP_MS = 10_000  # 10 seconds

    def __init__(
        self,
        chunk_duration_ms: int | None = None,
        overlap_ms: int | None = None,
    ) -> None:
        """Initialize the chunker with configuration.

        Args:
            chunk_duration_ms: Duration of each chunk in milliseconds.
            overlap_ms: Overlap between chunks in milliseconds.
        """
        self.chunk_duration_ms = chunk_duration_ms or self.DEFAULT_CHUNK_DURATION_MS
        self.overlap_ms = overlap_ms or self.DEFAULT_OVERLAP_MS

    def _detect_format(self, filename: str) -> str:
        """Detect audio format from filename.

        Args:
            filename: Original filename.

        Returns:
            Audio format string for pydub.
        """
        extension = filename.lower().rsplit(".", 1)[-1] if "." in filename else ""
        format_map = {
            "mp3": "mp3",
            "wav": "wav",
            "ogg": "ogg",
            "webm": "webm",
            "mp4": "mp4",
            "m4a": "m4a",
            "flac": "flac",
        }
        return format_map.get(extension, "mp3")

    def _get_export_format_and_mime(self, original_format: str) -> tuple[str, str]:
        """Get the export format and mime type for chunks.

        Args:
            original_format: Original audio format.

        Returns:
            Tuple of (export_format, mime_type).
        """
        # Use mp3 for most formats for compatibility
        format_mime_map = {
            "mp3": ("mp3", "audio/mpeg"),
            "wav": ("wav", "audio/wav"),
            "ogg": ("ogg", "audio/ogg"),
            "flac": ("flac", "audio/flac"),
        }
        return format_mime_map.get(original_format, ("mp3", "audio/mpeg"))

    def chunk_audio(
        self,
        audio_content: bytes,
        filename: str,
    ) -> list[AudioChunk]:
        """Split audio content into overlapping chunks.

        Args:
            audio_content: Audio file content as bytes.
            filename: Original filename for format detection.

        Returns:
            List of AudioChunk objects.

        Raises:
            RuntimeError: If audio processing fails.
        """
        try:
            # Detect format from filename
            audio_format = self._detect_format(filename)

            # Load audio using pydub
            audio_buffer = io.BytesIO(audio_content)
            audio = AudioSegment.from_file(audio_buffer, format=audio_format)

            total_duration_ms = len(audio)

            # If audio is shorter than chunk duration, return as single chunk
            if total_duration_ms <= self.chunk_duration_ms:
                mime_type, _ = mimetypes.guess_type(filename)
                return [
                    AudioChunk(
                        data=audio_content,
                        index=0,
                        start_ms=0,
                        end_ms=total_duration_ms,
                        mime_type=mime_type or "audio/mpeg",
                    )
                ]

            # Calculate chunk parameters
            export_format, mime_type = self._get_export_format_and_mime(audio_format)
            step_ms = self.chunk_duration_ms - self.overlap_ms
            chunks: list[AudioChunk] = []

            start_ms = 0
            index = 0

            while start_ms < total_duration_ms:
                # Calculate end position
                end_ms = min(start_ms + self.chunk_duration_ms, total_duration_ms)

                # Extract chunk
                chunk_audio = audio[start_ms:end_ms]

                # Export chunk to bytes
                chunk_buffer = io.BytesIO()
                chunk_audio.export(chunk_buffer, format=export_format)
                chunk_data = chunk_buffer.getvalue()

                chunks.append(
                    AudioChunk(
                        data=chunk_data,
                        index=index,
                        start_ms=start_ms,
                        end_ms=end_ms,
                        mime_type=mime_type,
                    )
                )

                # Move to next chunk position
                start_ms += step_ms
                index += 1

                # Avoid creating tiny final chunks
                if total_duration_ms - start_ms < self.overlap_ms:
                    break

            return chunks

        except Exception as e:
            raise RuntimeError(f"Failed to chunk audio: {e}") from e

    def get_total_duration_ms(
        self,
        audio_content: bytes,
        filename: str,
    ) -> int:
        """Get total duration of audio in milliseconds.

        Args:
            audio_content: Audio file content as bytes.
            filename: Original filename for format detection.

        Returns:
            Total duration in milliseconds.
        """
        audio_format = self._detect_format(filename)
        audio_buffer = io.BytesIO(audio_content)
        audio = AudioSegment.from_file(audio_buffer, format=audio_format)
        return len(audio)
