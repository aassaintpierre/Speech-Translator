import logging
import tempfile
import os
from pathlib import Path
from baseHandler import BaseHandler
from utils import create_temp_file, cleanup_temp_file

logger = logging.getLogger(__name__)


class GTTSHandler(BaseHandler):
    """Google Text-to-Speech handler"""
    
    def __init__(self, stop_event, queue_in, queue_out, setup_kwargs={}):
        self.language = setup_kwargs.get('language', 'en')
        self.slow = setup_kwargs.get('slow', False)
        self.service = setup_kwargs.get('service', 'gtts')
        self.tts = None
        super().__init__(stop_event, queue_in, queue_out)
    
    def setup(self):
        """Initialize the TTS service"""
        try:
            if self.service == 'gtts':
                from gtts import gTTS
                self.tts = gTTS
            else:
                raise ValueError(f"Unsupported TTS service: {self.service}")
            logger.info(f"TTS service initialized: {self.service}")
        except Exception as e:
            logger.error(f"Error initializing TTS service: {e}")
            raise e
    
    def process(self, text_data):
        """Process text data and return audio file path"""
        try:
            if not isinstance(text_data, str):
                logger.error(f"Expected string input, got: {type(text_data)}")
                return
            
            text = text_data.strip()
            if not text:
                logger.warning("Empty text input")
                return
            
            logger.debug(f"Synthesizing speech for: {text[:50]}...")
            
            # Create temporary output file
            output_file = create_temp_file('.mp3')
            
            # Generate speech
            tts_instance = self.tts(text=text, lang=self.language, slow=self.slow)
            tts_instance.save(output_file)
            
            if os.path.exists(output_file) and os.path.getsize(output_file) > 0:
                logger.info(f"Audio generated: {output_file}")
                yield output_file
            else:
                logger.error("Failed to generate audio file")
                cleanup_temp_file(output_file)
                
        except Exception as e:
            logger.error(f"Error in TTS processing: {e}")
            # Clean up temporary file if created
            if 'output_file' in locals():
                cleanup_temp_file(output_file)
    
    def cleanup(self):
        """Clean up resources"""
        logger.debug("TTS handler cleaned up")

