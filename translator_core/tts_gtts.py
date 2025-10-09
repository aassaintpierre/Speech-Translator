from __future__ import annotations

from gtts import gTTS


class GTTSVoice:
    """Text-to-Speech using gTTS."""

    def __init__(self, language: str = "en") -> None:
        self.default_language = language

    def synthesize(self, text: str, output_path: str, language: str | None = None, slow: bool = False) -> bool:
        lang = language or self.default_language
        tts = gTTS(text=text, lang=lang, slow=slow)
        tts.save(output_path)
        return True



