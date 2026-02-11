"""Unit tests for audio utilities."""

import io

import pytest
from pydub import AudioSegment

from app.utils.audio import AudioChunk, AudioChunker


class TestAudioChunk:
    """Tests for AudioChunk dataclass."""

    def test_audio_chunk_creation(self) -> None:
        """Test creating an AudioChunk."""
        chunk = AudioChunk(
            data=b"test_audio_data",
            index=0,
            start_ms=0,
            end_ms=10000,
            mime_type="audio/mpeg",
        )
        assert chunk.data == b"test_audio_data"
        assert chunk.index == 0
        assert chunk.start_ms == 0
        assert chunk.end_ms == 10000
        assert chunk.mime_type == "audio/mpeg"


class TestAudioChunker:
    """Tests for AudioChunker class."""

    def test_init_with_defaults(self) -> None:
        """Test AudioChunker initialization with default values."""
        chunker = AudioChunker()
        assert chunker.chunk_duration_ms == 600_000  # 10 minutes
        assert chunker.overlap_ms == 10_000  # 10 seconds

    def test_init_with_custom_values(self) -> None:
        """Test AudioChunker initialization with custom values."""
        chunker = AudioChunker(chunk_duration_ms=300_000, overlap_ms=5_000)
        assert chunker.chunk_duration_ms == 300_000
        assert chunker.overlap_ms == 5_000

    def test_detect_format_mp3(self) -> None:
        """Test format detection for mp3."""
        chunker = AudioChunker()
        assert chunker._detect_format("audio.mp3") == "mp3"

    def test_detect_format_wav(self) -> None:
        """Test format detection for wav."""
        chunker = AudioChunker()
        assert chunker._detect_format("audio.wav") == "wav"

    def test_detect_format_ogg(self) -> None:
        """Test format detection for ogg."""
        chunker = AudioChunker()
        assert chunker._detect_format("audio.ogg") == "ogg"

    def test_detect_format_m4a(self) -> None:
        """Test format detection for m4a."""
        chunker = AudioChunker()
        assert chunker._detect_format("audio.m4a") == "m4a"

    def test_detect_format_unknown_defaults_to_mp3(self) -> None:
        """Test format detection for unknown extension defaults to mp3."""
        chunker = AudioChunker()
        assert chunker._detect_format("audio.xyz") == "mp3"

    def test_detect_format_no_extension(self) -> None:
        """Test format detection for file without extension."""
        chunker = AudioChunker()
        assert chunker._detect_format("audiofile") == "mp3"

    def test_get_export_format_and_mime_mp3(self) -> None:
        """Test export format for mp3."""
        chunker = AudioChunker()
        fmt, mime = chunker._get_export_format_and_mime("mp3")
        assert fmt == "mp3"
        assert mime == "audio/mpeg"

    def test_get_export_format_and_mime_wav(self) -> None:
        """Test export format for wav."""
        chunker = AudioChunker()
        fmt, mime = chunker._get_export_format_and_mime("wav")
        assert fmt == "wav"
        assert mime == "audio/wav"

    def test_get_export_format_and_mime_unknown(self) -> None:
        """Test export format for unknown type defaults to mp3."""
        chunker = AudioChunker()
        fmt, mime = chunker._get_export_format_and_mime("unknown")
        assert fmt == "mp3"
        assert mime == "audio/mpeg"


class TestAudioChunkerWithRealAudio:
    """Tests for AudioChunker with real audio data."""

    @pytest.fixture
    def short_audio_bytes(self) -> bytes:
        """Create a short audio segment (5 seconds) as bytes."""
        # Create a 5-second silent audio segment
        audio = AudioSegment.silent(duration=5000)  # 5 seconds
        buffer = io.BytesIO()
        audio.export(buffer, format="mp3")
        return buffer.getvalue()

    @pytest.fixture
    def long_audio_bytes(self) -> bytes:
        """Create a longer audio segment (25 seconds) as bytes."""
        # Create a 25-second silent audio segment
        audio = AudioSegment.silent(duration=25000)  # 25 seconds
        buffer = io.BytesIO()
        audio.export(buffer, format="mp3")
        return buffer.getvalue()

    def test_chunk_short_audio_returns_single_chunk(
        self, short_audio_bytes: bytes
    ) -> None:
        """Test that short audio returns as a single chunk."""
        chunker = AudioChunker(chunk_duration_ms=10000, overlap_ms=1000)
        chunks = chunker.chunk_audio(short_audio_bytes, "test.mp3")

        assert len(chunks) == 1
        assert chunks[0].index == 0
        assert chunks[0].start_ms == 0

    def test_chunk_long_audio_creates_multiple_chunks(
        self, long_audio_bytes: bytes
    ) -> None:
        """Test that long audio is split into multiple chunks."""
        # 25 seconds audio with 10 second chunks and 2 second overlap
        # Step = 10 - 2 = 8 seconds
        # Chunks: 0-10, 8-18, 16-25 = 3 chunks
        chunker = AudioChunker(chunk_duration_ms=10000, overlap_ms=2000)
        chunks = chunker.chunk_audio(long_audio_bytes, "test.mp3")

        assert len(chunks) >= 2
        assert all(isinstance(chunk, AudioChunk) for chunk in chunks)

        # Verify chunks are properly indexed
        for i, chunk in enumerate(chunks):
            assert chunk.index == i
            assert chunk.mime_type == "audio/mpeg"

    def test_chunk_audio_overlap(self, long_audio_bytes: bytes) -> None:
        """Test that chunks have proper overlap."""
        chunker = AudioChunker(chunk_duration_ms=10000, overlap_ms=2000)
        chunks = chunker.chunk_audio(long_audio_bytes, "test.mp3")

        if len(chunks) >= 2:
            # Check that second chunk starts before first chunk ends (overlap)
            step = chunker.chunk_duration_ms - chunker.overlap_ms
            assert chunks[1].start_ms == step
            # The overlap means chunk[0].end_ms > chunk[1].start_ms
            assert chunks[0].end_ms > chunks[1].start_ms

    def test_get_total_duration(self, short_audio_bytes: bytes) -> None:
        """Test getting total audio duration."""
        chunker = AudioChunker()
        duration = chunker.get_total_duration_ms(short_audio_bytes, "test.mp3")

        # Should be approximately 5000ms (5 seconds)
        assert 4900 <= duration <= 5100

    def test_chunk_audio_invalid_data_raises_error(self) -> None:
        """Test that invalid audio data raises RuntimeError."""
        chunker = AudioChunker()

        with pytest.raises(RuntimeError) as exc_info:
            chunker.chunk_audio(b"not valid audio data", "test.mp3")

        assert "Failed to chunk audio" in str(exc_info.value)

    def test_chunk_indices_are_sequential(self, long_audio_bytes: bytes) -> None:
        """Test that chunk indices are sequential starting from 0."""
        chunker = AudioChunker(chunk_duration_ms=10000, overlap_ms=1000)
        chunks = chunker.chunk_audio(long_audio_bytes, "test.mp3")

        for i, chunk in enumerate(chunks):
            assert chunk.index == i

    def test_chunk_data_is_valid_audio(self, long_audio_bytes: bytes) -> None:
        """Test that chunk data can be loaded as audio."""
        chunker = AudioChunker(chunk_duration_ms=10000, overlap_ms=1000)
        chunks = chunker.chunk_audio(long_audio_bytes, "test.mp3")

        for chunk in chunks:
            # Verify each chunk can be loaded as audio
            buffer = io.BytesIO(chunk.data)
            loaded_audio = AudioSegment.from_file(buffer, format="mp3")
            assert len(loaded_audio) > 0
