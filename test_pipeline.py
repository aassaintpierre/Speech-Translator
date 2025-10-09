#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Test Script for Speech Translation Pipeline
Run this script to test the refactored pipeline
"""

import sys
import os
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    print("=== Checking Python Version ===")
    version = sys.version_info
    print(f"Python version: {version.major}.{version.minor}.{version.micro}")
    
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 3.8+ is required!")
        return False
    else:
        print("✅ Python version is compatible")
        return True

def check_dependencies():
    """Check if required dependencies are installed"""
    print("\n=== Checking Dependencies ===")
    
    required_packages = [
        'whisper',
        'gtts', 
        'deep_translator',
        'soundfile',
        'numpy',
        'torch',
        'torchaudio'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
            print(f"✅ {package} is installed")
        except ImportError:
            print(f"❌ {package} is missing")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\n❌ Missing packages: {', '.join(missing_packages)}")
        print("Run: pip install -r requirements.txt")
        return False
    else:
        print("\n✅ All dependencies are installed")
        return True

def test_imports():
    """Test importing our refactored modules"""
    print("\n=== Testing Module Imports ===")
    
    try:
        from baseHandler import BaseHandler
        print("✅ BaseHandler imported successfully")
    except Exception as e:
        print(f"❌ Failed to import BaseHandler: {e}")
        return False
    
    try:
        from STT.whisper_stt_handler import WhisperSTTHandler
        print("✅ WhisperSTTHandler imported successfully")
    except Exception as e:
        print(f"❌ Failed to import WhisperSTTHandler: {e}")
        return False
    
    try:
        from Translation.google_translation_handler import GoogleTranslationHandler
        print("✅ GoogleTranslationHandler imported successfully")
    except Exception as e:
        print(f"❌ Failed to import GoogleTranslationHandler: {e}")
        return False
    
    try:
        from TTS.gtts_handler import GTTSHandler
        print("✅ GTTSHandler imported successfully")
    except Exception as e:
        print(f"❌ Failed to import GTTSHandler: {e}")
        return False
    
    try:
        from utils import ThreadManager
        print("✅ ThreadManager imported successfully")
    except Exception as e:
        print(f"❌ Failed to import ThreadManager: {e}")
        return False
    
    return True

def test_basic_functionality():
    """Test basic functionality without actual processing"""
    print("\n=== Testing Basic Functionality ===")
    
    try:
        from threading import Event
        from queue import Queue
        
        # Test BaseHandler
        from baseHandler import BaseHandler
        
        class TestHandler(BaseHandler):
            def process(self, data):
                yield f"Processed: {data}"
        
        stop_event = Event()
        queue_in = Queue()
        queue_out = Queue()
        
        handler = TestHandler(stop_event, queue_in, queue_out)
        print("✅ BaseHandler instantiated successfully")
        
        # Test argument classes
        from arguments_classes.module_arguments import ModuleArguments
        from arguments_classes.whisper_stt_arguments import WhisperSTTArguments
        from arguments_classes.google_translation_arguments import GoogleTranslationArguments
        from arguments_classes.gtts_arguments import GTTSArguments
        
        module_args = ModuleArguments()
        stt_args = WhisperSTTArguments()
        translation_args = GoogleTranslationArguments()
        tts_args = GTTSArguments()
        
        print("✅ Argument classes instantiated successfully")
        
        return True
        
    except Exception as e:
        print(f"❌ Basic functionality test failed: {e}")
        return False

def test_pipeline_structure():
    """Test that the pipeline structure is correct"""
    print("\n=== Testing Pipeline Structure ===")
    
    try:
        from s2s_pipeline import (
            parse_arguments,
            setup_logger,
            initialize_queues_and_events,
            build_pipeline
        )
        
        # Test argument parsing
        original_argv = sys.argv
        sys.argv = ['test_script.py', '--stt-model-size', 'tiny']
        args = parse_arguments()
        sys.argv = original_argv
        print("✅ Argument parsing works")
        
        # Test logger setup
        setup_logger('info')
        print("✅ Logger setup works")
        
        # Test queue initialization
        queues = initialize_queues_and_events()
        expected_keys = ['stop_event', 'audio_input_queue', 'text_output_queue', 
                        'translation_output_queue', 'audio_output_queue']
        for key in expected_keys:
            if key not in queues:
                raise ValueError(f"Missing queue: {key}")
        print("✅ Queue initialization works")
        
        return True
        
    except Exception as e:
        print(f"❌ Pipeline structure test failed: {e}")
        return False

def show_usage_examples():
    """Show usage examples"""
    print("\n=== Usage Examples ===")
    print("""
1. Basic usage:
   python speech_translator_new.py --input-file input.wav --output-file output.mp3

2. Custom settings:
   python speech_translator_new.py \\
       --input-file input.wav \\
       --output-file output.mp3 \\
       --stt-model-size small \\
       --translation-target-lang fr \\
       --tts-language fr

3. Interactive mode:
   python speech_translator_new.py

4. Test the pipeline:
   python test_pipeline.py
""")

def main():
    """Main test function"""
    print("=== Speech Translation Pipeline - Test Suite ===")
    print("Testing the refactored pipeline based on speech-to-speech-main architecture")
    
    tests = [
        ("Python Version", check_python_version),
        ("Dependencies", check_dependencies),
        ("Module Imports", test_imports),
        ("Basic Functionality", test_basic_functionality),
        ("Pipeline Structure", test_pipeline_structure)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n--- {test_name} ---")
        if test_func():
            passed += 1
        else:
            print(f"❌ {test_name} test failed")
    
    print(f"\n=== Test Results ===")
    print(f"Passed: {passed}/{total}")
    
    if passed == total:
        print("🎉 All tests passed! The refactored pipeline is ready to use.")
        show_usage_examples()
        return True
    else:
        print("❌ Some tests failed. Please check the errors above.")
        print("\n=== Installation Guide ===")
        print("1. Install Python 3.8+ from https://python.org")
        print("2. Install dependencies: pip install -r requirements.txt")
        print("3. Run this test again: python test_pipeline.py")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)