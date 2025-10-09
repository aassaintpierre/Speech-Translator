from __future__ import annotations

from dataclasses import dataclass
from typing import Optional, Dict, Any

from .asr_whisper import WhisperASR
from .translator_google import GoogleTextTranslator
from .tts_gtts import GTTSVoice


@dataclass
class PipelineResult:
    original_text: str
    translated_text: str
    output_audio: str
    target_language: str


class TranslationPipeline:
    """High-level orchestrator for ASR -> Translate -> TTS."""

    def __init__(
        self,
        asr: WhisperASR,
        translator: GoogleTextTranslator,
        tts: GTTSVoice,
    ) -> None:
        self.asr = asr
        self.translator = translator
        self.tts = tts

    def run(
        self,
        audio_path: str,
        target_language: str,
        source_language: str = "auto",
        output_path: Optional[str] = None,
        asr_kwargs: Optional[Dict[str, Any]] = None,
        tts_slow: bool = False,
    ) -> Optional[PipelineResult]:
        asr_kwargs = asr_kwargs or {}

        text = self.asr.transcribe(audio_path, **asr_kwargs)
        if not text:
            return None

        translated = self.translator.translate(text, target_language, source_language)
        if not translated:
            return None

        output_file = output_path or f"translated_audio_{target_language}.mp3"
        ok = self.tts.synthesize(translated, output_file, language=target_language, slow=tts_slow)
        if not ok:
            return None

        return PipelineResult(
            original_text=text,
            translated_text=translated,
            output_audio=output_file,
            target_language=target_language,
        )



