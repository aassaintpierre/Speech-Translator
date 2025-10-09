<<<<<<< HEAD
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Example usage of the Speech Translator
"""

from speech_translator import SpeechTranslator

def example_translation():
    """Example of how to use the SpeechTranslator class"""
    
    # Initialize the translator
    translator = SpeechTranslator(whisper_model="base")
    
    # Example 1: Simple translation
    print("=== Example 1: Simple Translation ===")
    result = translator.process_audio_file(
        audio_path="input_audio.wav",  # Your audio file
        target_language="es",          # Translate to Spanish
        source_language="auto",        # Auto-detect source language
        output_path="output_spanish.mp3"
    )
    
    if result:
        print(f"Original: {result['original_text']}")
        print(f"Translated: {result['translated_text']}")
        print(f"Audio saved: {result['output_audio']}")
    
    # Example 2: Step-by-step process
    print("\n=== Example 2: Step-by-step Process ===")
    
    # Step 1: Audio to text
    text = translator.audio_to_text("input_audio.wav")



    if text:
        print(f"Transcribed text: {text}")
        
        # Step 2: Translate
        translated = translator.translate_text(text, "fr", "en")  # English to French
        if translated:
            print(f"Translated text: {translated}")
            
            # Step 3: Text to audio
            success = translator.text_to_audio(translated, "output_french.mp3", "fr")
            if success:
                print("Audio conversion successful!")

def batch_translation_example():
    """Example of batch processing multiple audio files"""
    
    translator = SpeechTranslator()
    
    # List of audio files to process
    audio_files = [
        "audio1.wav",
        "audio2.mp3", 
        "audio3.m4a"
    ]
    
    target_languages = ["es", "fr", "de"]  # Different target languages
    
    for i, (audio_file, target_lang) in enumerate(zip(audio_files, target_languages)):
        print(f"\nProcessing file {i+1}: {audio_file}")
        
        result = translator.process_audio_file(
            audio_path=audio_file,
            target_language=target_lang,
            output_path=f"output_{i+1}_{target_lang}.mp3"
        )
        
        if result:
            print(f"✓ Successfully translated to {target_lang}")
        else:
            print(f"✗ Failed to translate {audio_file}")

if __name__ == "__main__":
    print("Speech Translator Examples")
    print("=" * 30)
    
    # Run examples (uncomment the ones you want to test)
    # example_translation()
    # batch_translation_example()
    
    print("\nTo run examples:")
    print("1. Make sure you have audio files ready")
    print("2. Uncomment the example functions above")
    print("3. Update file paths to match your audio files")
    print("4. Run: python example_usage.py")
=======
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Example usage of the Speech Translator
"""

from speech_translator import SpeechTranslator

def example_translation():
    """Example of how to use the SpeechTranslator class"""
    
    # Initialize the translator
    translator = SpeechTranslator(whisper_model="base")
    
    # Example 1: Simple translation
    print("=== Example 1: Simple Translation ===")
    result = translator.process_audio_file(
        audio_path="input_audio.wav",  # Your audio file
        target_language="es",          # Translate to Spanish
        source_language="auto",        # Auto-detect source language
        output_path="output_spanish.mp3"
    )
    
    if result:
        print(f"Original: {result['original_text']}")
        print(f"Translated: {result['translated_text']}")
        print(f"Audio saved: {result['output_audio']}")
    
    # Example 2: Step-by-step process
    print("\n=== Example 2: Step-by-step Process ===")
    
    # Step 1: Audio to text
    text = translator.audio_to_text("input_audio.wav")
    if text:
        print(f"Transcribed text: {text}")
        
        # Step 2: Translate
        translated = translator.translate_text(text, "fr", "en")  # English to French
        if translated:
            print(f"Translated text: {translated}")
            
            # Step 3: Text to audio
            success = translator.text_to_audio(translated, "output_french.mp3", "fr")
            if success:
                print("Audio conversion successful!")

def batch_translation_example():
    """Example of batch processing multiple audio files"""
    
    translator = SpeechTranslator()
    
    # List of audio files to process
    audio_files = [
        "audio1.wav",
        "audio2.mp3", 
        "audio3.m4a"
    ]
    
    target_languages = ["es", "fr", "de"]  # Different target languages
    
    for i, (audio_file, target_lang) in enumerate(zip(audio_files, target_languages)):
        print(f"\nProcessing file {i+1}: {audio_file}")
        
        result = translator.process_audio_file(
            audio_path=audio_file,
            target_language=target_lang,
            output_path=f"output_{i+1}_{target_lang}.mp3"
        )
        
        if result:
            print(f"✓ Successfully translated to {target_lang}")
        else:
            print(f"✗ Failed to translate {audio_file}")

if __name__ == "__main__":
    print("Speech Translator Examples")
    print("=" * 30)
    
    # Run examples (uncomment the ones you want to test)
    # example_translation()
    # batch_translation_example()
    
    print("\nTo run examples:")
    print("1. Make sure you have audio files ready")
    print("2. Uncomment the example functions above")
    print("3. Update file paths to match your audio files")
    print("4. Run: python example_usage.py")
>>>>>>> 4766ae09e7ae89d4b8e431e6294e5fe918c4fddf
