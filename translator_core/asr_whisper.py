from __future__ import annotations

from typing import Optional, Dict, Any

import whisper


class WhisperASR:
    """Speech recognition using OpenAI Whisper."""

    def __init__(self, model_size: str = "base") -> None:
        self.model_size = model_size
        self._model = None

    def load(self) -> None:
        if self._model is None:
            self._model = whisper.load_model(self.model_size)

    def transcribe(self, audio_path: str, **kwargs: Dict[str, Any]) -> Optional[str]:
        self.load()
        result = self._model.transcribe(audio_path, **kwargs)
        text = result.get("text", "").strip()
        return text or None



