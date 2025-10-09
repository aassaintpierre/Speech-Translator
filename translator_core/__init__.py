"""
Core modules for the speech translation pipeline.

Modules:
- asr_whisper: Speech recognition via OpenAI Whisper
- translator_google: Text translation via Google Translate
- tts_gtts: Text-to-Speech via gTTS
- pipeline: High-level orchestration pipeline
"""

from .asr_whisper import WhisperASR
from .translator_google import GoogleTextTranslator
from .tts_gtts import GTTSVoice
from .pipeline import TranslationPipeline

__all__ = [
    "WhisperASR",
    "GoogleTextTranslator",
    "GTTSVoice",
    "TranslationPipeline",
]



