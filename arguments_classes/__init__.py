from dataclasses import dataclass
from typing import Optional


@dataclass
class ModuleArguments:
    """Arguments for the main module configuration"""
    mode: str = "local"  # local or socket
    device: str = "cpu"  # cpu, cuda, mps
    log_level: str = "info"  # debug, info, warning, error
    local_mac_optimal_settings: Optional[str] = None


@dataclass
class WhisperSTTArguments:
    """Arguments for Whisper STT handler"""
    stt_model_size: str = "base"  # tiny, base, small, medium, large
    stt_device: str = "cpu"
    stt_language: Optional[str] = None  # auto-detect if None


@dataclass
class GoogleTranslationArguments:
    """Arguments for Google Translation handler"""
    translation_source_lang: str = "auto"  # auto-detect
    translation_target_lang: str = "en"
    translation_service: str = "google"  # google, deep_translator


@dataclass
class GTTSArguments:
    """Arguments for Google TTS handler"""
    tts_language: str = "en"
    tts_slow: bool = False
    tts_service: str = "gtts"  # gtts, pyttsx3


@dataclass
class SocketReceiverArguments:
    """Arguments for socket receiver"""
    recv_host: str = "localhost"
    recv_port: int = 8000
    chunk_size: int = 1024


@dataclass
class SocketSenderArguments:
    """Arguments for socket sender"""
    send_host: str = "localhost"
    send_port: int = 8001

