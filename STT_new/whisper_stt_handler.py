import logging
import whisper
from baseHandler import BaseHandler
from rich.console import Console

logger = logging.getLogger(__name__)
console = Console()

SUPPORTED_LANGUAGES = [
    "en", "fr", "es", "zh", "ja", "ko", "hi", "de", "pt", "pl", "it", "nl",
    "ar", "ru", "ht"  # Added more languages
]


class WhisperSTTHandler(BaseHandler):
    """
    Handles the Speech To Text generation using a Whisper model.
    """

    def setup(
        self,
        model_name="base",
        device="cpu",
        language=None,
        gen_kwargs={},
    ):
        self.device = device
        self.gen_kwargs = gen_kwargs
        self.start_language = language
        self.last_language = language if language != "auto" else None
        
        # Load Whisper model
        logger.info(f"Loading Whisper model: {model_name}")
        self.model = whisper.load_model(model_name, device=device)
        logger.info(f"Whisper model {model_name} loaded successfully")
        
        self.warmup()

    def warmup(self):
        logger.info(f"Warming up {self.__class__.__name__}")
        
        # Create a dummy audio file for warmup
        import numpy as np
        import tempfile
        import os
        
        # Generate dummy audio (1 second of silence)
        dummy_audio = np.zeros(16000, dtype=np.float32)
        
        with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp_file:
            import soundfile as sf
            sf.write(tmp_file.name, dummy_audio, 16000)
            
            try:
                # Warmup transcription
                _ = self.model.transcribe(tmp_file.name, **self.gen_kwargs)
                logger.info(f"{self.__class__.__name__}: warmed up successfully")
            except Exception as e:
                logger.warning(f"Warmup failed: {e}")
            finally:
                os.unlink(tmp_file.name)

    def process(self, audio_path):
        logger.debug("Transcribing with Whisper...")
        
        try:
            # Transcribe audio
            result = self.model.transcribe(
                audio_path, 
                language=self.last_language if self.last_language != "auto" else None,
                **self.gen_kwargs
            )
            
            text = result["text"].strip()
            detected_language = result.get("language", self.last_language)
            
            # Update language if auto-detection is enabled
            if self.start_language == "auto" and detected_language:
                self.last_language = detected_language
            
            logger.debug("Finished Whisper transcription")
            console.print(f"[yellow]USER: {text}")
            logger.debug(f"Detected Language: {detected_language}")
            
            if self.start_language == "auto":
                detected_language += "-auto"
                
            yield (text, detected_language)
            
        except Exception as e:
            logger.error(f"Error in Whisper transcription: {e}")
            yield ("", "error")

