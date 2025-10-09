#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Speech Translation Pipeline - Demo Script
This script demonstrates how to use the refactored pipeline
"""

import os
import sys
import tempfile
from pathlib import Path

def create_demo_audio():
    """Create a simple demo audio file (text-based simulation)"""
    print("Creating demo audio file...")
    
    # Create a temporary text file that simulates audio input
    demo_text = "Hello, this is a test of the speech translation pipeline."
    demo_file = tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False)
    demo_file.write(demo_text)
    demo_file.close()
    
    print(f"Demo text created: {demo_file.name}")
    print(f"Content: {demo_text}")
    return demo_file.name

def simulate_pipeline():
    """Simulate the pipeline without actual audio processing"""
    print("\n=== Simulating Speech Translation Pipeline ===")
    
    # Simulate STT
    print("\n1. Speech-to-Text (STT):")
    print("   Input: Audio file")
    print("   Output: 'Hello, this is a test of the speech translation pipeline.'")
    
    # Simulate Translation
    print("\n2. Translation:")
    print("   Input: 'Hello, this is a test of the speech translation pipeline.'")
    print("   Output: 'Bonjour, ceci est un test du pipeline de traduction vocale.'")
    
    # Simulate TTS
    print("\n3. Text-to-Speech (TTS):")
    print("   Input: 'Bonjour, ceci est un test du pipeline de traduction vocale.'")
    print("   Output: Audio file in French")
    
    print("\n✅ Pipeline simulation completed!")

def show_real_usage():
    """Show how to use the real pipeline"""
    print("\n=== Real Pipeline Usage ===")
    
    print("\nTo use the real pipeline with actual audio files:")
    print("""
1. Prepare an audio file (WAV, MP3, M4A, etc.)
2. Run the pipeline:

   # Basic usage
   python speech_translator_new.py --input-file your_audio.wav --output-file output.mp3
   
   # Custom language settings
   python speech_translator_new.py \\
       --input-file your_audio.wav \\
       --output-file output.mp3 \\
       --translation-target-lang es \\
       --tts-language es
   
   # Interactive mode
   python speech_translator_new.py

3. Check the output audio file
""")

def show_architecture():
    """Show the pipeline architecture"""
    print("\n=== Pipeline Architecture ===")
    print("""
Audio Input → STT Handler → Text Output
                ↓
Text Input → Translation Handler → Translated Text
                ↓
Translated Text → TTS Handler → Audio Output

Components:
- BaseHandler: Base class for all components
- WhisperSTTHandler: Speech-to-Text using Whisper
- GoogleTranslationHandler: Text translation using Google Translate
- GTTSHandler: Text-to-Speech using Google TTS
- ThreadManager: Manages all pipeline threads
- Queues: Handle data flow between components
""")

def main():
    """Main demo function"""
    print("=== Speech Translation Pipeline - Demo ===")
    print("Refactored version based on speech-to-speech-main architecture")
    
    # Check if we can import our modules
    try:
        from baseHandler import BaseHandler
        from STT.whisper_stt_handler import WhisperSTTHandler
        from Translation.google_translation_handler import GoogleTranslationHandler
        from TTS.gtts_handler import GTTSHandler
        from utils import ThreadManager
        
        print("✅ All modules imported successfully!")
        
        # Show architecture
        show_architecture()
        
        # Simulate pipeline
        simulate_pipeline()
        
        # Show real usage
        show_real_usage()
        
        print("\n=== Demo Complete ===")
        print("The refactored pipeline is ready to use!")
        print("Run 'python speech_translator_new.py --help' for more options.")
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("\nPlease run the installation script first:")
        print("install_and_test.bat")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        print("Please check your installation and try again.")

if __name__ == "__main__":
    main()

