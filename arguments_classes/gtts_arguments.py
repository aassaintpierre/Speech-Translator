from dataclasses import dataclass


@dataclass
class GTTSArguments:
    """Arguments for Google TTS handler"""
    tts_language: str = "en"
    tts_slow: bool = False
    tts_service: str = "gtts"  # gtts, pyttsx3