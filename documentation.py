#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Speech Translation Pipeline - Documentation and Usage Guide
Refactored version based on speech-to-speech-main architecture
"""

def show_project_structure():
    """Display the final project structure"""
    print("=== FINAL PROJECT STRUCTURE ===")
    print("""
speech_translator/
├── baseHandler.py                    # Base class for all pipeline components
├── s2s_pipeline.py                   # Main pipeline orchestrator
├── speech_translator_new.py          # New main script
├── test_pipeline.py                  # Test suite
├── requirements.txt                  # Updated dependencies
├── arguments_classes/                 # Configuration classes
│   ├── __init__.py
│   ├── module_arguments.py           # Main module configuration
│   ├── whisper_stt_arguments.py      # STT configuration
│   ├── google_translation_arguments.py # Translation configuration
│   ├── gtts_arguments.py             # TTS configuration
│   ├── socket_receiver_arguments.py  # Socket receiver config
│   └── socket_sender_arguments.py   # Socket sender config
├── STT/                              # Speech-to-Text modules
│   ├── __init__.py
│   └── whisper_stt_handler.py        # Whisper STT handler
├── Translation/                      # Translation modules
│   ├── __init__.py
│   └── google_translation_handler.py # Google Translate handler
├── TTS/                              # Text-to-Speech modules
│   ├── __init__.py
│   └── gtts_handler.py               # Google TTS handler
├── utils/                            # Utility modules
│   ├── __init__.py
│   ├── thread_manager.py             # Thread management
│   └── utils.py                      # General utilities
└── translator_core/                  # Legacy modules (kept for compatibility)
    ├── __init__.py
    ├── asr_whisper.py
    ├── translator_google.py
    ├── tts_gtts.py
    └── pipeline.py
""")


def show_usage_examples():
    """Show usage examples"""
    print("\n=== USAGE EXAMPLES ===")
    
    print("\n1. Command Line Usage:")
    print("""
# Basic usage with default settings
python speech_translator_new.py --input-file input.wav --output-file output.mp3

# Custom model and language settings
python speech_translator_new.py \\
    --input-file input.wav \\
    --output-file output.mp3 \\
    --stt-model-size small \\
    --translation-target-lang fr \\
    --tts-language fr

# Interactive mode (no input file specified)
python speech_translator_new.py
""")
    
    print("\n2. Programmatic Usage:")
    print("""
from s2s_pipeline import build_pipeline, initialize_queues_and_events
from threading import Event
from queue import Queue

# Create pipeline
queues = initialize_queues_and_events()
pipeline = build_pipeline(args, queues)

# Process audio file
queues['audio_input_queue'].put('input.wav')
pipeline.start()

# Get result
result = queues['audio_output_queue'].get()
print(f"Output audio: {result}")
""")
    
    print("\n3. Individual Component Usage:")
    print("""
# STT only
from STT.whisper_stt_handler import WhisperSTTHandler
from threading import Event
from queue import Queue

stop_event = Event()
queue_in = Queue()
queue_out = Queue()

stt = WhisperSTTHandler(stop_event, queue_in, queue_out, {
    'model_size': 'base',
    'device': 'cpu'
})

queue_in.put('audio.wav')
stt.run()
text = queue_out.get()
print(f"Transcribed: {text}")
""")


def show_key_improvements():
    """Show key improvements over the original"""
    print("\n=== KEY IMPROVEMENTS ===")
    
    improvements = [
        "✓ Modular Architecture: Each component (STT, Translation, TTS) is separate and reusable",
        "✓ Thread-based Pipeline: Uses queues and threads for efficient processing",
        "✓ Configuration Classes: Clean argument handling with dataclasses",
        "✓ Error Handling: Robust error handling and logging throughout",
        "✓ Extensibility: Easy to add new STT, translation, or TTS services",
        "✓ Resource Management: Proper cleanup of temporary files and resources",
        "✓ Logging: Comprehensive logging for debugging and monitoring",
        "✓ Cross-platform: Works on Windows, macOS, and Linux",
        "✓ Socket Support: Ready for network-based audio streaming",
        "✓ Testing: Comprehensive test suite included"
    ]
    
    for improvement in improvements:
        print(improvement)


def show_installation_guide():
    """Show installation guide"""
    print("\n=== INSTALLATION GUIDE ===")
    
    print("\n1. Install Python Dependencies:")
    print("pip install -r requirements.txt")
    
    print("\n2. Install FFmpeg:")
    print("""
Windows (using chocolatey):
    choco install ffmpeg

macOS (using homebrew):
    brew install ffmpeg

Linux (Ubuntu/Debian):
    sudo apt update
    sudo apt install ffmpeg
""")
    
    print("\n3. Test Installation:")
    print("python test_pipeline.py")


def show_migration_guide():
    """Show migration guide from old to new version"""
    print("\n=== MIGRATION GUIDE ===")
    
    print("\nOld Usage:")
    print("""
from speech_translator import SpeechTranslator

translator = SpeechTranslator(whisper_model="base")
result = translator.process_audio_file(
    audio_path="input.wav",
    target_language="es",
    output_path="output.mp3"
)
""")
    
    print("\nNew Usage:")
    print("""
# Command line
python speech_translator_new.py --input-file input.wav --output-file output.mp3 --translation-target-lang es

# Or programmatically
from s2s_pipeline import build_pipeline, initialize_queues_and_events
# ... (see programmatic usage example above)
""")


def main():
    """Main documentation function"""
    show_project_structure()
    show_key_improvements()
    show_usage_examples()
    show_installation_guide()
    show_migration_guide()
    
    print("\n=== NEXT STEPS ===")
    print("1. Install Python and dependencies")
    print("2. Run: python test_pipeline.py")
    print("3. Test with: python speech_translator_new.py --input-file your_audio.wav")
    print("4. Check logs for any issues")
    print("\nThe refactored pipeline is ready to use!")


if __name__ == "__main__":
    main()

