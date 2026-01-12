"""STT (Speech-to-Text) API endpoints."""

from typing import Annotated

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile, status

from app.core.container import get_stt_service
from app.models import ExpressionCreate
from app.services.interfaces import STTService

router = APIRouter()


@router.post(
    "/process",
    response_model=list[ExpressionCreate],
    summary="Process audio file with STT",
)
async def process_audio(
    file: Annotated[UploadFile, File(description="Audio file to process")],
    service: Annotated[STTService, Depends(get_stt_service)],
) -> list[ExpressionCreate]:
    """Process an audio file and extract Japanese expressions using STT.

    Uses Gemini AI to transcribe the audio and extract vocabulary with translations.

    Args:
        file: Audio file to process.
        service: STT service instance.

    Returns:
        List of extracted expressions.

    Raises:
        HTTPException: If processing fails.
    """
    # Validate file type
    allowed_types = {
        "audio/mpeg",
        "audio/mp3",
        "audio/wav",
        "audio/x-wav",
        "audio/ogg",
        "audio/webm",
        "audio/mp4",
        "audio/m4a",
        "audio/x-m4a",
    }

    content_type = file.content_type or ""
    if content_type not in allowed_types:
        # Check by extension if content type is not reliable
        filename = file.filename or ""
        valid_extensions = {".mp3", ".wav", ".ogg", ".webm", ".mp4", ".m4a"}
        if not any(filename.lower().endswith(ext) for ext in valid_extensions):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Invalid file type: {content_type}. Allowed types: mp3, wav, ogg, webm, mp4, m4a",
            )

    try:
        # Read file content
        audio_content = await file.read()

        # Process with STT service
        expressions = await service.process_audio(
            audio_content=audio_content,
            filename=file.filename or "audio.mp3",
        )

        return expressions

    except RuntimeError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e),
        ) from e
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to process audio: {str(e)}",
        ) from e
