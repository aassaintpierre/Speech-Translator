#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Final Test Script for Complete Speech Translation Pipeline
Tests all components of the refactored pipeline
"""

import sys
import os
import tempfile
import logging
from pathlib import Path

def setup_logging():
    """Setup logging for tests"""
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    )

def test_project_structure():
    """Test that all required files and directories exist"""
    print("\n=== Testing Project Structure ===")
    
    required_files = [
        "baseHandler.py",
        "s2s_pipeline.py", 
        "speech_translator_new.py",
        "test_pipeline.py",
        "requirements.txt",
        "requirements_mac.txt",
        "LICENSE",
        "Dockerfile",
        "docker-compose.yml",
        "listen_and_play.py"
    ]
    
    required_dirs = [
        "arguments_classes",
        "STT",
        "Translation", 
        "TTS",
        "utils",
        "connections",
        "VAD"
    ]
    
    missing_files = []
    missing_dirs = []
    
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
        else:
            print(f"✅ {file}")
    
    for dir in required_dirs:
        if not os.path.exists(dir):
            missing_dirs.append(dir)
        else:
            print(f"✅ {dir}/")
    
    if missing_files or missing_dirs:
        print(f"\n❌ Missing files: {missing_files}")
        print(f"❌ Missing directories: {missing_dirs}")
        return False
    
    print("\n✅ All required files and directories exist")
    return True

def test_imports():
    """Test importing all modules"""
    print("\n=== Testing Module Imports ===")
    
    modules_to_test = [
        ("baseHandler", "BaseHandler"),
        ("STT.whisper_stt_handler", "WhisperSTTHandler"),
        ("Translation.google_translation_handler", "GoogleTranslationHandler"),
        ("TTS.gtts_handler", "GTTSHandler"),
        ("utils.thread_manager", "ThreadManager"),
        ("utils.utils", "convert_audio_format"),
        ("connections.local_audio_streamer", "LocalAudioStreamer"),
        ("connections.socket_receiver", "SocketReceiver"),
        ("connections.socket_sender", "SocketSender"),
        ("VAD.vad_handler", "VADHandler"),
        ("VAD.vad_iterator", "VADIterator"),
    ]
    
    failed_imports = []
    
    for module_name, class_name in modules_to_test:
        try:
            module = __import__(module_name, fromlist=[class_name])
            getattr(module, class_name)
            print(f"✅ {module_name}.{class_name}")
        except Exception as e:
            print(f"❌ {module_name}.{class_name}: {e}")
            failed_imports.append((module_name, class_name))
    
    if failed_imports:
        print(f"\n❌ Failed imports: {failed_imports}")
        return False
    
    print("\n✅ All modules imported successfully")
    return True

def test_argument_classes():
    """Test argument classes"""
    print("\n=== Testing Argument Classes ===")
    
    try:
        from arguments_classes.module_arguments import ModuleArguments
        from arguments_classes.whisper_stt_arguments import WhisperSTTArguments
        from arguments_classes.google_translation_arguments import GoogleTranslationArguments
        from arguments_classes.gtts_arguments import GTTSArguments
        from arguments_classes.socket_receiver_arguments import SocketReceiverArguments
        from arguments_classes.socket_sender_arguments import SocketSenderArguments
        from arguments_classes.vad_arguments import VADHandlerArguments
        
        # Test instantiation
        module_args = ModuleArguments()
        stt_args = WhisperSTTArguments()
        translation_args = GoogleTranslationArguments()
        tts_args = GTTSArguments()
        recv_args = SocketReceiverArguments()
        send_args = SocketSenderArguments()
        vad_args = VADHandlerArguments()
        
        print("✅ All argument classes instantiated successfully")
        return True
        
    except Exception as e:
        print(f"❌ Argument classes test failed: {e}")
        return False

def test_pipeline_components():
    """Test pipeline components"""
    print("\n=== Testing Pipeline Components ===")
    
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
        print("✅ BaseHandler works")
        
        # Test ThreadManager
        from utils import ThreadManager
        manager = ThreadManager([handler])
        print("✅ ThreadManager works")
        
        # Test utility functions
        from utils import create_temp_file, cleanup_temp_file, validate_audio_file
        
        temp_file = create_temp_file('.txt')
        cleanup_temp_file(temp_file)
        print("✅ Utility functions work")
        
        return True
        
    except Exception as e:
        print(f"❌ Pipeline components test failed: {e}")
        return False

def test_pipeline_structure():
    """Test pipeline structure"""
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

def test_docker_files():
    """Test Docker configuration files"""
    print("\n=== Testing Docker Configuration ===")
    
    try:
        # Check Dockerfile
        with open("Dockerfile", "r") as f:
            dockerfile_content = f.read()
            if "FROM pytorch/pytorch" in dockerfile_content:
                print("✅ Dockerfile is valid")
            else:
                print("❌ Dockerfile is invalid")
                return False
        
        # Check docker-compose.yml
        with open("docker-compose.yml", "r") as f:
            compose_content = f.read()
            if "services:" in compose_content and "pipeline:" in compose_content:
                print("✅ docker-compose.yml is valid")
            else:
                print("❌ docker-compose.yml is invalid")
                return False
        
        return True
        
    except Exception as e:
        print(f"❌ Docker configuration test failed: {e}")
        return False

def show_usage_guide():
    """Show usage guide"""
    print("\n=== Usage Guide ===")
    print("""
🚀 The Speech Translation Pipeline is ready to use!

📋 Quick Start:
1. Install Python 3.8+ and add to PATH
2. Install dependencies: pip install -r requirements.txt
3. Run tests: python test_pipeline.py
4. Use the pipeline:

   # Basic usage
   python speech_translator_new.py --input-file input.wav --output-file output.mp3
   
   # Custom settings
   python speech_translator_new.py \\
       --input-file input.wav \\
       --output-file output.mp3 \\
       --stt-model-size small \\
       --translation-target-lang fr \\
       --tts-language fr
   
   # Interactive mode
   python speech_translator_new.py

🐳 Docker Usage:
   docker build -t speech-translator .
   docker run -p 8000:8000 -p 8001:8001 speech-translator

🌐 Socket Mode:
   # Start server
   python s2s_pipeline.py --mode socket
   
   # Start client
   python listen_and_play.py

📁 Project Structure:
   ✅ baseHandler.py - Base class for all components
   ✅ s2s_pipeline.py - Main pipeline orchestrator
   ✅ speech_translator_new.py - New main script
   ✅ arguments_classes/ - Configuration classes
   ✅ STT/ - Speech-to-Text modules
   ✅ Translation/ - Translation modules
   ✅ TTS/ - Text-to-Speech modules
   ✅ utils/ - Utility modules
   ✅ connections/ - Network communication
   ✅ VAD/ - Voice Activity Detection
   ✅ Docker files - Container support
   ✅ LICENSE - Apache 2.0 license

🎯 Features:
   ✅ Modular architecture based on speech-to-speech-main
   ✅ Thread-based pipeline with queues
   ✅ Multiple STT, translation, and TTS options
   ✅ Socket support for network streaming
   ✅ Docker containerization
   ✅ Comprehensive error handling
   ✅ Cross-platform support
   ✅ Extensive logging
""")

def main():
    """Main test function"""
    print("=" * 60)
    print("Speech Translation Pipeline - Final Test Suite")
    print("Refactored based on speech-to-speech-main architecture")
    print("=" * 60)
    
    setup_logging()
    
    tests = [
        ("Project Structure", test_project_structure),
        ("Module Imports", test_imports),
        ("Argument Classes", test_argument_classes),
        ("Pipeline Components", test_pipeline_components),
        ("Pipeline Structure", test_pipeline_structure),
        ("Docker Configuration", test_docker_files),
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n--- {test_name} ---")
        if test_func():
            passed += 1
        else:
            print(f"❌ {test_name} test failed")
    
    print(f"\n" + "=" * 60)
    print(f"Test Results: {passed}/{total} tests passed")
    print("=" * 60)
    
    if passed == total:
        print("🎉 ALL TESTS PASSED!")
        print("✅ The refactored Speech Translation Pipeline is complete and ready!")
        show_usage_guide()
        return True
    else:
        print("❌ Some tests failed. Please check the errors above.")
        print("\n🔧 Troubleshooting:")
        print("1. Ensure Python 3.8+ is installed and in PATH")
        print("2. Install dependencies: pip install -r requirements.txt")
        print("3. Check file permissions and directory structure")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)