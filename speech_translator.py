
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Speech Translation Pipeline
Takes audio input -> converts to text -> translates -> converts to audio output
"""

import os
import sys
import subprocess
import tempfile
from pathlib import Path
from translator_core import (
    WhisperASR,
    GoogleTextTranslator,
    GTTSVoice,
    TranslationPipeline,
)

class SpeechTranslator:
    def __init__(self, whisper_model="base"):
        """
        Initialize the speech translator
        
        Args:
            whisper_model (str): Whisper model size ('tiny', 'base', 'small', 'medium', 'large')
        """
        self.whisper_model = whisper_model
        # Core components (renamed variants)
        self._asr = WhisperASR(model_size=self.whisper_model)
        self._translator = GoogleTextTranslator()
        self._tts = GTTSVoice()
        self._pipeline = TranslationPipeline(
            asr=self._asr, translator=self._translator, tts=self._tts
        )
        self.supported_languages = {
            'en': 'English',
            'es': 'Spanish', 
            'fr': 'French',
            'de': 'German',
            'it': 'Italian',
            'pt': 'Portuguese',
            'ru': 'Russian',
            'ja': 'Japanese',
            'ko': 'Korean',
            'zh': 'Chinese',
            'ar': 'Arabic',
            'hi': 'Hindi',
            'ht': 'Haitian Creole'
        }
        
    def load_whisper_model(self):
        """Load the Whisper model for speech recognition"""
        try:
            print(f"Loading Whisper model: {self.whisper_model}")
            self._asr.load()
            print("Whisper model loaded successfully!")
        except Exception as e:
            print(f"Error loading Whisper model: {e}")
            sys.exit(1)
    
    def audio_to_text(self, audio_path):
        """
        Convert audio file to text using Whisper
        
        Args:
            audio_path (str): Path to audio file
            
        Returns:
            str: Transcribed text
        """
        try:
            if not self._asr:
                self.load_whisper_model()
            print(f"Transcribing audio: {audio_path}")
            transcribed_text = self._asr.transcribe(audio_path)
            if transcribed_text is None:
                print("Transcription returned empty text")
                return None
            print(f"Transcription: {transcribed_text}")
            return transcribed_text
        except Exception as e:
            print(f"Error transcribing audio: {e}")
            return None
    
    def translate_text(self, text, target_language, source_language='auto'):
        """
        Translate text to target language
        
        Args:
            text (str): Text to translate
            target_language (str): Target language code (e.g., 'en', 'es', 'fr')
            source_language (str): Source language code or 'auto' for auto-detection
            
        Returns:
            str: Translated text
        """
        try:
            print(f"Translating from {source_language} to {target_language}")
            translated_text = self._translator.translate(text, target_language, source_language)
            if translated_text is None:
                print("Translation returned empty text")
                return None
            print(f"Translation: {translated_text}")
            return translated_text
        except Exception as e:
            print(f"Error translating text: {e}")
            return None
    
    def text_to_audio(self, text, output_path, language):
        """
        Convert text to audio using gTTS
        
        Args:
            text (str): Text to convert to speech
            output_path (str): Path to save audio file
            language (str): Language code for TTS
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            print(f"Converting text to audio in {language}")
            ok = self._tts.synthesize(text, output_path, language=language, slow=False)
            if ok:
                print(f"Audio saved to: {output_path}")
            return ok
        except Exception as e:
            print(f"Error converting text to audio: {e}")
            return False
    
    def convert_audio_format(self, input_path, output_path, target_format='wav'):
        """
        Convert audio file to different format using ffmpeg
        
        Args:
            input_path (str): Input audio file path
            output_path (str): Output audio file path
            target_format (str): Target format (wav, mp3, etc.)
        """
        try:
            cmd = [
                'ffmpeg', '-i', input_path, 
                '-y',  # Overwrite output file
                output_path
            ]
            subprocess.run(cmd, check=True, capture_output=True)
            print(f"Audio converted to {target_format}")
        except subprocess.CalledProcessError as e:
            print(f"Error converting audio format: {e}")
        except FileNotFoundError:
            print("FFmpeg not found. Please install FFmpeg.")
    
    def process_audio_file(self, audio_path, target_language, source_language='auto', output_path=None):
        """
        Complete pipeline: audio -> text -> translation -> audio
        
        Args:
            audio_path (str): Path to input audio file
            target_language (str): Target language code
            source_language (str): Source language code or 'auto'
            output_path (str): Path for output audio file
            
        Returns:
            dict: Results containing original text, translated text, and output path
        """
        result = self._pipeline.run(
            audio_path=audio_path,
            target_language=target_language,
            source_language=source_language,
            output_path=output_path,
        )
        if not result:
            return None
        return {
            'original_text': result.original_text,
            'translated_text': result.translated_text,
            'output_audio': result.output_audio,
            'target_language': result.target_language,
        }
    
    def list_supported_languages(self):
        """Print list of supported languages"""
        print("Supported languages:")
        for code, name in self.supported_languages.items():
            print(f"  {code}: {name}")

def main():
    """Main function to run the speech translator"""
    translator = SpeechTranslator(whisper_model="base")
    
    print("=== Speech Translation Pipeline ===")
    print("This tool will:")
    print("1. Take an audio input")
    print("2. Convert it to text")
    print("3. Translate to desired language")
    print("4. Convert translated text to audio")
    print()
    
    # Show supported languages
    translator.list_supported_languages()
    print()
    
    # Get input audio file
    audio_path = input("Enter path to audio file: ").strip()
    if not os.path.exists(audio_path):
        print(f"Error: File {audio_path} not found!")
        return
    
    # Get target language
    target_lang = input("Enter target language code (e.g., 'en', 'es', 'fr'): ").strip().lower()
    if target_lang not in translator.supported_languages:
        print(f"Warning: {target_lang} not in supported languages list. Trying anyway...")
    
    # Get source language (optional)
    source_lang = input("Enter source language code or 'auto' for auto-detection: ").strip().lower()
    if not source_lang:
        source_lang = 'auto'
    
    # Get output path (optional)
    output_path = input("Enter output audio path (or press Enter for default): ").strip()
    if not output_path:
        output_path = None
    
    print("\n" + "="*50)
    print("Processing...")
    print("="*50)
    
    # Run the complete pipeline
    result = translator.process_audio_file(
        audio_path=audio_path,
        target_language=target_lang,
        source_language=source_lang,
        output_path=output_path
    )
    
    if result:
        print("\n" + "="*50)
        print("SUCCESS! Translation completed.")
        print("="*50)
        print(f"Original text: {result['original_text']}")
        print(f"Translated text: {result['translated_text']}")
        print(f"Output audio: {result['output_audio']}")
        print(f"Target language: {translator.supported_languages.get(result['target_language'], result['target_language'])}")
    else:
        print("\nTranslation failed. Please check your input and try again.")

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Speech Translation Pipeline
Takes audio input -> converts to text -> translates -> converts to audio output
"""

import os
import sys
import subprocess
import tempfile
from pathlib import Path
import whisper
from gtts import gTTS
from deep_translator import GoogleTranslator
import soundfile as sf
import numpy as np

class SpeechTranslator:
    def __init__(self, whisper_model="base"):
        """
        Initialize the speech translator
        
        Args:
            whisper_model (str): Whisper model size ('tiny', 'base', 'small', 'medium', 'large')
        """
        self.whisper_model = whisper_model
        self.model = None
        self.supported_languages = {
            'en': 'English',
            'es': 'Spanish', 
            'fr': 'French',
            'de': 'German',
            'it': 'Italian',
            'pt': 'Portuguese',
            'ru': 'Russian',
            'ja': 'Japanese',
            'ko': 'Korean',
            'zh': 'Chinese',
            'ar': 'Arabic',
            'hi': 'Hindi',
            'ht': 'Haitian Creole'
        }
        
    def load_whisper_model(self):
        """Load the Whisper model for speech recognition"""
        try:
            print(f"Loading Whisper model: {self.whisper_model}")
            self.model = whisper.load_model(self.whisper_model)
            print("Whisper model loaded successfully!")
        except Exception as e:
            print(f"Error loading Whisper model: {e}")
            sys.exit(1)
    
    def audio_to_text(self, audio_path):
        """
        Convert audio file to text using Whisper
        
        Args:
            audio_path (str): Path to audio file
            
        Returns:
            str: Transcribed text
        """
        if not self.model:
            self.load_whisper_model()
            
        try:
            print(f"Transcribing audio: {audio_path}")
            result = self.model.transcribe(audio_path)
            transcribed_text = result["text"].strip()
            print(f"Transcription: {transcribed_text}")
            return transcribed_text
        except Exception as e:
            print(f"Error transcribing audio: {e}")
            return None
    
    def translate_text(self, text, target_language, source_language='auto'):
        """
        Translate text to target language
        
        Args:
            text (str): Text to translate
            target_language (str): Target language code (e.g., 'en', 'es', 'fr')
            source_language (str): Source language code or 'auto' for auto-detection
            
        Returns:
            str: Translated text
        """
        try:
            print(f"Translating from {source_language} to {target_language}")
            translator = GoogleTranslator(source=source_language, target=target_language)
            translated_text = translator.translate(text)
            print(f"Translation: {translated_text}")
            return translated_text
        except Exception as e:
            print(f"Error translating text: {e}")
            return None
    
    def text_to_audio(self, text, output_path, language):
        """
        Convert text to audio using gTTS
        
        Args:
            text (str): Text to convert to speech
            output_path (str): Path to save audio file
            language (str): Language code for TTS
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            print(f"Converting text to audio in {language}")
            tts = gTTS(text=text, lang=language, slow=False)
            tts.save(output_path)
            print(f"Audio saved to: {output_path}")
            return True
        except Exception as e:
            print(f"Error converting text to audio: {e}")
            return False
    
    def convert_audio_format(self, input_path, output_path, target_format='wav'):
        """
        Convert audio file to different format using ffmpeg
        
        Args:
            input_path (str): Input audio file path
            output_path (str): Output audio file path
            target_format (str): Target format (wav, mp3, etc.)
        """
        try:
            cmd = [
                'ffmpeg', '-i', input_path, 
                '-y',  # Overwrite output file
                output_path
            ]
            subprocess.run(cmd, check=True, capture_output=True)
            print(f"Audio converted to {target_format}")
        except subprocess.CalledProcessError as e:
            print(f"Error converting audio format: {e}")
        except FileNotFoundError:
            print("FFmpeg not found. Please install FFmpeg.")
    
    def process_audio_file(self, audio_path, target_language, source_language='auto', output_path=None):
        """
        Complete pipeline: audio -> text -> translation -> audio
        
        Args:
            audio_path (str): Path to input audio file
            target_language (str): Target language code
            source_language (str): Source language code or 'auto'
            output_path (str): Path for output audio file
            
        Returns:
            dict: Results containing original text, translated text, and output path
        """
        # Step 1: Audio to Text
        original_text = self.audio_to_text(audio_path)
        if not original_text:
            return None
            
        # Step 2: Translate Text
        translated_text = self.translate_text(original_text, target_language, source_language)
        if not translated_text:
            return None
            
        # Step 3: Text to Audio
        if not output_path:
            output_path = f"translated_audio_{target_language}.mp3"
            
        success = self.text_to_audio(translated_text, output_path, target_language)
        if not success:
            return None
            
        return {
            'original_text': original_text,
            'translated_text': translated_text,
            'output_audio': output_path,
            'target_language': target_language
        }
    
    def list_supported_languages(self):
        """Print list of supported languages"""
        print("Supported languages:")
        for code, name in self.supported_languages.items():
            print(f"  {code}: {name}")

def main():
    """Main function to run the speech translator"""
    translator = SpeechTranslator(whisper_model="base")
    
    print("=== Speech Translation Pipeline ===")
    print("This tool will:")
    print("1. Take an audio input")
    print("2. Convert it to text")
    print("3. Translate to desired language")
    print("4. Convert translated text to audio")
    print()
    
    # Show supported languages
    translator.list_supported_languages()
    print()
    
    # Get input audio file
    audio_path = input("Enter path to audio file: ").strip()
    if not os.path.exists(audio_path):
        print(f"Error: File {audio_path} not found!")
        return
    
    # Get target language
    target_lang = input("Enter target language code (e.g., 'en', 'es', 'fr'): ").strip().lower()
    if target_lang not in translator.supported_languages:
        print(f"Warning: {target_lang} not in supported languages list. Trying anyway...")
    
    # Get source language (optional)
    source_lang = input("Enter source language code or 'auto' for auto-detection: ").strip().lower()
    if not source_lang:
        source_lang = 'auto'
    
    # Get output path (optional)
    output_path = input("Enter output audio path (or press Enter for default): ").strip()
    if not output_path:
        output_path = None
    
    print("\n" + "="*50)
    print("Processing...")
    print("="*50)
    
    # Run the complete pipeline
    result = translator.process_audio_file(
        audio_path=audio_path,
        target_language=target_lang,
        source_language=source_lang,
        output_path=output_path
    )
    
    if result:
        print("\n" + "="*50)
        print("SUCCESS! Translation completed.")
        print("="*50)
        print(f"Original text: {result['original_text']}")
        print(f"Translated text: {result['translated_text']}")
        print(f"Output audio: {result['output_audio']}")
        print(f"Target language: {translator.supported_languages.get(result['target_language'], result['target_language'])}")
    else:
        print("\nTranslation failed. Please check your input and try again.")

if __name__ == "__main__":
    main()
print("version locale")
