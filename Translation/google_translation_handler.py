import logging
from baseHandler import BaseHandler

logger = logging.getLogger(__name__)


class GoogleTranslationHandler(BaseHandler):
    """Google Translate-based text translation handler"""
    
    def __init__(self, stop_event, queue_in, queue_out, setup_kwargs={}):
        self.source_lang = setup_kwargs.get('source_lang', 'auto')
        self.target_lang = setup_kwargs.get('target_lang', 'en')
        self.service = setup_kwargs.get('service', 'google')
        self.translator = None
        super().__init__(stop_event, queue_in, queue_out)
    
    def setup(self):
        """Initialize the translation service"""
        try:
            if self.service == 'google':
                from deep_translator import GoogleTranslator
                self.translator = GoogleTranslator
            else:
                raise ValueError(f"Unsupported translation service: {self.service}")
            logger.info(f"Translation service initialized: {self.service}")
        except Exception as e:
            logger.error(f"Error initializing translation service: {e}")
            raise e
    
    def process(self, text_data):
        """Process text data and return translated text"""
        try:
            if not isinstance(text_data, str):
                logger.error(f"Expected string input, got: {type(text_data)}")
                return
            
            text = text_data.strip()
            if not text:
                logger.warning("Empty text input")
                return
            
            logger.debug(f"Translating text: {text[:50]}...")
            
            # Translate text
            if self.source_lang == 'auto':
                translated_text = self.translator(source='auto', target=self.target_lang).translate(text)
            else:
                translated_text = self.translator(source=self.source_lang, target=self.target_lang).translate(text)
            
            if translated_text:
                logger.info(f"Translation: {translated_text}")
                yield translated_text
            else:
                logger.warning("Empty translation result")
                
        except Exception as e:
            logger.error(f"Error in translation processing: {e}")
    
    def cleanup(self):
        """Clean up resources"""
        logger.debug("Translation handler cleaned up")

