@echo off
echo ========================================
echo Speech Translation Pipeline - Demo
echo ========================================
echo.
echo This script demonstrates the refactored speech translation pipeline
echo based on the speech-to-speech-main architecture.
echo.
echo Project Structure:
echo.
echo speech_translator/
echo ├── baseHandler.py                    # Base class for all components
echo ├── s2s_pipeline.py                   # Main pipeline orchestrator
echo ├── speech_translator_new.py          # New main script
echo ├── test_pipeline.py                  # Test suite
echo ├── arguments_classes/                 # Configuration classes
echo │   ├── module_arguments.py
echo │   ├── whisper_stt_arguments.py
echo │   ├── google_translation_arguments.py
echo │   ├── gtts_arguments.py
echo │   └── socket_*_arguments.py
echo ├── STT/                              # Speech-to-Text modules
echo │   └── whisper_stt_handler.py
echo ├── Translation/                      # Translation modules
echo │   └── google_translation_handler.py
echo ├── TTS/                              # Text-to-Speech modules
echo │   └── gtts_handler.py
echo └── utils/                            # Utility modules
echo     ├── thread_manager.py
echo     └── utils.py
echo.
echo ========================================
echo Key Improvements:
echo ========================================
echo ✓ Modular Architecture: Each component is separate and reusable
echo ✓ Thread-based Pipeline: Uses queues and threads for efficiency
echo ✓ Configuration Classes: Clean argument handling with dataclasses
echo ✓ Error Handling: Robust error handling and logging
echo ✓ Extensibility: Easy to add new services
echo ✓ Resource Management: Proper cleanup of temporary files
echo ✓ Cross-platform: Works on Windows, macOS, and Linux
echo ✓ Socket Support: Ready for network-based streaming
echo ✓ Testing: Comprehensive test suite included
echo.
echo ========================================
echo Usage Examples:
echo ========================================
echo.
echo 1. Command Line Usage:
echo    python speech_translator_new.py --input-file input.wav --output-file output.mp3
echo.
echo 2. Custom Settings:
echo    python speech_translator_new.py ^
echo        --input-file input.wav ^
echo        --output-file output.mp3 ^
echo        --stt-model-size small ^
echo        --translation-target-lang fr ^
echo        --tts-language fr
echo.
echo 3. Interactive Mode:
echo    python speech_translator_new.py
echo.
echo ========================================
echo Installation Steps:
echo ========================================
echo.
echo 1. Install Python 3.8+ and add to PATH
echo 2. Install FFmpeg:
echo    - Windows: choco install ffmpeg
echo    - macOS: brew install ffmpeg
echo    - Linux: sudo apt install ffmpeg
echo 3. Install dependencies: pip install -r requirements.txt
echo 4. Test: python test_pipeline.py
echo.
echo ========================================
echo Migration from Old Version:
echo ========================================
echo.
echo Old Usage:
echo    from speech_translator import SpeechTranslator
echo    translator = SpeechTranslator(whisper_model="base")
echo    result = translator.process_audio_file(...)
echo.
echo New Usage:
echo    python speech_translator_new.py --input-file input.wav --output-file output.mp3
echo.
echo ========================================
echo The refactored pipeline is ready to use!
echo ========================================
pause

