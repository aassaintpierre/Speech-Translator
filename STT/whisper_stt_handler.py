import logging
import tempfile
from pathlib import Path
from baseHandler import BaseHandler
from utils import validate_audio_file, create_temp_file, cleanup_temp_file

logger = logging.getLogger(__name__)


class WhisperSTTHandler(BaseHandler):
    """Whisper-based Speech-to-Text handler"""
    
    def __init__(self, stop_event, queue_in, queue_out, setup_kwargs={}):
        self.model_size = setup_kwargs.get('model_size', 'base')
        self.device = setup_kwargs.get('device', 'cpu')
        self.language = setup_kwargs.get('language', None)
        self.model = None
        super().__init__(stop_event, queue_in, queue_out)
    
    def setup(self):
        """Load the Whisper model"""
        try:
            import whisper
            logger.info(f"Loading Whisper model: {self.model_size}")
            self.model = whisper.load_model(self.model_size, device=self.device)
            logger.info("Whisper model loaded successfully")
        except Exception as e:
            logger.error(f"Error loading Whisper model: {e}")
            raise e
    
    def process(self, audio_data):
        """Process audio data and return transcribed text"""
        try:
            # Handle different input types
            if isinstance(audio_data, str):
                # File path
                audio_path = audio_data
                if not validate_audio_file(audio_path):
                    logger.error(f"Invalid audio file: {audio_path}")
                    return
            elif isinstance(audio_data, bytes):
                # Raw audio data
                temp_file = create_temp_file('.wav')
                with open(temp_file, 'wb') as f:
                    f.write(audio_data)
                audio_path = temp_file
            else:
                logger.error(f"Unsupported audio data type: {type(audio_data)}")
                return
            
            # Transcribe audio
            logger.debug(f"Transcribing audio: {audio_path}")
            result = self.model.transcribe(
                audio_path,
                language=self.language,
                fp16=False if self.device == 'cpu' else True
            )
            
            transcribed_text = result["text"].strip()
            
            # Clean up temporary file if created
            if isinstance(audio_data, bytes):
                cleanup_temp_file(audio_path)
            
            if transcribed_text:
                logger.info(f"Transcription: {transcribed_text}")
                yield transcribed_text
            else:
                logger.warning("Empty transcription result")
                
        except Exception as e:
            logger.error(f"Error in Whisper STT processing: {e}")
            # Clean up temporary file if created
            if isinstance(audio_data, bytes) and 'temp_file' in locals():
                cleanup_temp_file(temp_file)
    
    def cleanup(self):
        """Clean up resources"""
        if self.model:
            del self.model
            logger.debug("Whisper model cleaned up")

