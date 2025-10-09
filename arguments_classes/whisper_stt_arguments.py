from dataclasses import dataclass
from typing import Optional


@dataclass
class WhisperSTTArguments:
    """Arguments for Whisper STT handler"""
    stt_model_size: str = "base"  # tiny, base, small, medium, large
    stt_device: str = "cpu"
    stt_language: Optional[str] = None  # auto-detect if None