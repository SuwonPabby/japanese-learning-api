"""Gemini STT service implementation."""

import json
import mimetypes
import re

from google import genai
from google.genai import types

from app.models import ExpressionCreate
from app.services.interfaces import STTService
from app.utils.furigana import generate_furigana_html


class GeminiSTTService(STTService):
    """Gemini-based Speech-to-Text service implementation."""

    def __init__(self, api_key: str) -> None:
        """Initialize the service with Gemini API key.

        Args:
            api_key: Google Gemini API key.
        """
        self._client = genai.Client(api_key=api_key)
        # Gemini 3.0 Flash Preview - Pro 수준의 인텔리전스를 Flash 속도로
        self._model_name = "gemini-3-flash-preview"

    async def process_audio(
        self, audio_content: bytes, filename: str
    ) -> list[ExpressionCreate]:
        """Process audio file and extract Japanese expressions.

        Uses Gemini's multimodal capabilities to transcribe Japanese audio
        and extract vocabulary with translations.

        Args:
            audio_content: Audio file content as bytes.
            filename: Original filename for mime type detection.

        Returns:
            List of extracted expressions.
        """
        # Detect mime type
        mime_type, _ = mimetypes.guess_type(filename)
        if not mime_type:
            mime_type = "audio/mpeg"  # Default for common audio files

        # Create prompt for extraction
        prompt = """
이 일본어 오디오 파일을 듣고 일본어 표현들을 추출해주세요.

각 표현에 대해 다음 정보를 JSON 형식으로 반환해주세요:
- japanese: 일본어 원문
- korean: 한국어 번역
- reading: 일본어 읽기 (히라가나/가타카나)
- notes: 추가 설명 (선택사항, 문법 포인트나 사용 맥락 등)

응답은 반드시 아래 형식의 JSON 배열로만 반환해주세요:
[
  {
    "japanese": "こんにちは",
    "korean": "안녕하세요",
    "reading": "こんにちは",
    "notes": "일반적인 인사말"
  }
]

오디오에서 들리는 모든 의미 있는 일본어 표현을 추출해주세요.
"""

        try:
            # Create audio part for Gemini
            audio_part = types.Part.from_bytes(
                data=audio_content,
                mime_type=mime_type,
            )

            # Generate response using async API
            # Gemini 3.0 Flash의 thinking 기능으로 정확한 추출
            response = await self._client.aio.models.generate_content(
                model=self._model_name,
                contents=[prompt, audio_part],
                config=types.GenerateContentConfig(
                    temperature=0.1,
                    max_output_tokens=8192,
                    thinking_config=types.ThinkingConfig(thinking_level="medium"),
                ),
            )

            # Parse response
            return self._parse_response(response.text)

        except Exception as e:
            # Log error and raise
            print(f"Gemini STT error: {e}")
            raise RuntimeError(f"Failed to process audio: {str(e)}") from e

    def _parse_response(self, response_text: str) -> list[ExpressionCreate]:
        """Parse Gemini response into ExpressionCreate list.

        Args:
            response_text: Raw response from Gemini.

        Returns:
            List of parsed expressions.
        """
        try:
            # Try to extract JSON from response
            # Sometimes Gemini wraps JSON in markdown code blocks
            json_match = re.search(r"\[[\s\S]*\]", response_text)
            if json_match:
                json_str = json_match.group()
                data = json.loads(json_str)

                expressions = []
                for item in data:
                    japanese_text = item.get("japanese", "")
                    furigana_html = generate_furigana_html(japanese_text) if japanese_text else None
                    expressions.append(
                        ExpressionCreate(
                            japanese=japanese_text,
                            korean=item.get("korean", ""),
                            reading=item.get("reading"),
                            notes=item.get("notes"),
                            furigana_html=furigana_html,
                        )
                    )
                return expressions

            return []

        except json.JSONDecodeError:
            print(f"Failed to parse Gemini response: {response_text}")
            return []
