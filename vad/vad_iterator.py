import torchaudio
import numpy as np
import torch
import logging
from baseHandler import BaseHandler

logger = logging.getLogger(__name__)


class VADIterator:
    """Voice Activity Detection Iterator"""
    
    def __init__(
        self,
        model,
        threshold: float = 0.5,
        sampling_rate: int = 16000,
        min_silence_duration_ms: int = 100,
        speech_pad_ms: int = 30,
    ):
        """
        Voice Activity Detection Iterator
        
        Parameters:
        ----------
        model: preloaded silero VAD model
        threshold: float (default - 0.5)
            Speech threshold. Probabilities ABOVE this value are considered as SPEECH.
        sampling_rate: int (default - 16000)
            Currently silero VAD models support 8000 and 16000 sample rates
        min_silence_duration_ms: int (default - 100 milliseconds)
            Wait for min_silence_duration_ms before separating speech chunks
        speech_pad_ms: int (default - 30 milliseconds)
            Final speech chunks are padded by speech_pad_ms each side
        """
        
        self.model = model
        self.threshold = threshold
        self.sampling_rate = sampling_rate
        self.is_speaking = False
        self.buffer = []

        if sampling_rate not in [8000, 16000]:
            raise ValueError(
                "VADIterator does not support sampling rates other than [8000, 16000]"
            )

        self.min_silence_samples = sampling_rate * min_silence_duration_ms / 1000
        self.speech_pad_samples = sampling_rate * speech_pad_ms / 1000
        self.reset_states()

    def reset_states(self):
        """Reset VAD states"""
        if hasattr(self.model, 'reset_states'):
            self.model.reset_states()
        self.triggered = False
        self.temp_end = 0
        self.current_sample = 0

    @torch.no_grad()
    def __call__(self, x):
        """
        Process audio chunk for voice activity detection
        
        Parameters:
        ----------
        x: torch.Tensor
            audio chunk
            
        Returns:
        -------
        spoken_utterance: list or None
            List of audio chunks if speech detected, None otherwise
        """
        
        if not torch.is_tensor(x):
            try:
                x = torch.Tensor(x)
            except Exception:
                raise TypeError("Audio cannot be casted to tensor. Cast it manually")

        window_size_samples = len(x[0]) if x.dim() == 2 else len(x)
        self.current_sample += window_size_samples

        try:
            speech_prob = self.model(x, self.sampling_rate).item()
        except Exception as e:
            logger.warning(f"VAD model error: {e}")
            return None

        if (speech_prob >= self.threshold) and self.temp_end:
            self.temp_end = 0

        if (speech_prob >= self.threshold) and not self.triggered:
            self.triggered = True
            return None

        if (speech_prob < self.threshold - 0.15) and self.triggered:
            if not self.temp_end:
                self.temp_end = self.current_sample
            if self.current_sample - self.temp_end < self.min_silence_samples:
                return None
            else:
                # end of speech
                self.temp_end = 0
                self.triggered = False
                spoken_utterance = self.buffer
                self.buffer = []
                return spoken_utterance

        if self.triggered:
            self.buffer.append(x)

        return None