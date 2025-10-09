from __future__ import annotations

from typing import Optional

from deep_translator import GoogleTranslator


class GoogleTextTranslator:
    """Wrapper around deep_translator.GoogleTranslator."""

    def __init__(self, source_language: str = "auto") -> None:
        self.source_language = source_language

    def translate(self, text: str, target_language: str, source_language: Optional[str] = None) -> Optional[str]:
        src = source_language or self.source_language
        translator = GoogleTranslator(source=src, target=target_language)
        translated_text = translator.translate(text)
        return translated_text or None



