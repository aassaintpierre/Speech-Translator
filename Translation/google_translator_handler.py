import logging
from baseHandler import BaseHandler
from rich.console import Console
from deep_translator import GoogleTranslator

logger = logging.getLogger(__name__)
console = Console()


class GoogleTranslatorHandler(BaseHandler):
    """
    Handles text translation using Google Translate.
    """

    def setup(
        self,
        source_language="auto",
        target_language="en",
        service_url=None,
    ):
        self.source_language = source_language
        self.target_language = target_language
        self.service_url = service_url
        
        logger.info(f"Google Translator initialized: {source_language} -> {target_language}")

    def process(self, input_data):
        logger.debug("Translating text...")
        
        if isinstance(input_data, tuple):
            text, language_code = input_data
            # Use detected language as source if available
            if language_code and language_code != "error":
                if language_code.endswith("-auto"):
                    source_lang = language_code[:-5]  # Remove "-auto" suffix
                else:
                    source_lang = language_code
            else:
                source_lang = self.source_language
        else:
            text = input_data
            source_lang = self.source_language
        
        try:
            if source_lang == "auto":
                # Let Google auto-detect
                translator = GoogleTranslator(target=self.target_language)
            else:
                translator = GoogleTranslator(source=source_lang, target=self.target_language)
            
            translated_text = translator.translate(text)
            
            logger.debug("Translation completed")
            console.print(f"[blue]TRANSLATED: {translated_text}")
            
            yield (translated_text, self.target_language)
            
        except Exception as e:
            logger.error(f"Error in translation: {e}")
            yield ("", "error")

