import logging
import os
import sys
from copy import copy
from pathlib import Path
from queue import Queue
from threading import Event
from typing import Optional
from sys import platform
#from stt.whisper_stt_handler import WhisperSTTHandler

from baseHandler import BaseHandler
from arguments_classes.module_arguments import ModuleArguments
from arguments_classes.whisper_stt_arguments import WhisperSTTArguments
from arguments_classes.google_translation_arguments import GoogleTranslationArguments
from arguments_classes.gtts_arguments import GTTSArguments
from arguments_classes.socket_receiver_arguments import SocketReceiverArguments
from arguments_classes.socket_sender_arguments import SocketSenderArguments
from utils import ThreadManager

logger = logging.getLogger(__name__)


def rename_args(args, prefix):
    """
    Rename arguments by removing the prefix and prepares the gen_kwargs.
    """
    gen_kwargs = {}
    for key in copy(args.__dict__):
        if key.startswith(prefix):
            value = args.__dict__.pop(key)
            new_key = key[len(prefix) + 1 :]  # Remove prefix and underscore
            if new_key.startswith("gen_"):
                gen_kwargs[new_key[4:]] = value  # Remove 'gen_' and add to dict
            else:
                args.__dict__[new_key] = value

    args.__dict__["gen_kwargs"] = gen_kwargs


def parse_arguments():
    """Parse command line arguments"""
    import argparse
    
    parser = argparse.ArgumentParser(description="Speech Translation Pipeline")
    
    # Module arguments
    parser.add_argument("--mode", default="local", choices=["local", "socket"], 
                       help="Mode: local or socket")
    parser.add_argument("--device", default="cpu", choices=["cpu", "cuda", "mps"], 
                       help="Device to use")
    parser.add_argument("--log-level", default="info", 
                       choices=["debug", "info", "warning", "error"], 
                       help="Log level")
    
    # STT arguments
    parser.add_argument("--stt-model-size", default="base", 
                       choices=["tiny", "base", "small", "medium", "large"], 
                       help="Whisper model size")
    parser.add_argument("--stt-device", default="cpu", 
                       help="STT device")
    parser.add_argument("--stt-language", default=None, 
                       help="STT language (auto-detect if None)")
    
    # Translation arguments
    parser.add_argument("--translation-source-lang", default="auto", 
                       help="Source language for translation")
    parser.add_argument("--translation-target-lang", default="en", 
                       help="Target language for translation")
    parser.add_argument("--translation-service", default="google", 
                       help="Translation service")
    
    # TTS arguments
    parser.add_argument("--tts-language", default="en", 
                       help="TTS language")
    parser.add_argument("--tts-slow", action="store_true", 
                       help="Use slow TTS")
    parser.add_argument("--tts-service", default="gtts", 
                       help="TTS service")
    
    # Socket arguments
    parser.add_argument("--recv-host", default="localhost", 
                       help="Socket receiver host")
    parser.add_argument("--recv-port", type=int, default=8000, 
                       help="Socket receiver port")
    parser.add_argument("--send-host", default="localhost", 
                       help="Socket sender host")
    parser.add_argument("--send-port", type=int, default=8001, 
                       help="Socket sender port")
    parser.add_argument("--chunk-size", type=int, default=1024, 
                       help="Socket chunk size")
    
    # Input/Output arguments
    parser.add_argument("--input-file", help="Input audio file")
    parser.add_argument("--output-file", help="Output audio file")
    
    return parser.parse_args()


def setup_logger(log_level):
    """Setup logging configuration"""
    logging.basicConfig(
        level=log_level.upper(),
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    )


def optimal_mac_settings(mac_optimal_settings: Optional[str], *handler_kwargs):
    """Apply optimal settings for macOS"""
    if mac_optimal_settings:
        for kwargs in handler_kwargs:
            if hasattr(kwargs, "device"):
                kwargs.device = "mps"
            if hasattr(kwargs, "mode"):
                kwargs.mode = "local"


def check_mac_settings(module_kwargs):
    """Check macOS-specific settings"""
    if platform == "darwin":
        if module_kwargs.device == "cuda":
            raise ValueError(
                "Cannot use CUDA on macOS. Please set the device to 'cpu' or 'mps'."
            )


def overwrite_device_argument(common_device: Optional[str], *handler_kwargs):
    """Overwrite device arguments with common device"""
    if common_device:
        for kwargs in handler_kwargs:
            if hasattr(kwargs, "stt_device"):
                kwargs.stt_device = common_device
            if hasattr(kwargs, "tts_device"):
                kwargs.tts_device = common_device


def prepare_module_args(module_kwargs, *handler_kwargs):
    """Prepare module arguments"""
    optimal_mac_settings(module_kwargs.local_mac_optimal_settings, module_kwargs)
    if platform == "darwin":
        check_mac_settings(module_kwargs)
    overwrite_device_argument(module_kwargs.device, *handler_kwargs)


def initialize_queues_and_events():
    """Initialize queues and events for the pipeline"""
    return {
        "stop_event": Event(),
        "audio_input_queue": Queue(),
        "text_output_queue": Queue(),
        "translation_output_queue": Queue(),
        "audio_output_queue": Queue(),
    }


def build_pipeline(
    args,
    queues_and_events,
):
    """Build the complete translation pipeline"""
    stop_event = queues_and_events["stop_event"]
    audio_input_queue = queues_and_events["audio_input_queue"]
    text_output_queue = queues_and_events["text_output_queue"]
    translation_output_queue = queues_and_events["translation_output_queue"]
    audio_output_queue = queues_and_events["audio_output_queue"]
    
    # Import handlers
    from STT.whisper_stt_handler import WhisperSTTHandler
    from Translation.google_translation_handler import GoogleTranslationHandler
    from TTS.gtts_handler import GTTSHandler
    
    # Create handlers
    stt_handler = WhisperSTTHandler(
        stop_event,
        queue_in=audio_input_queue,
        queue_out=text_output_queue,
        setup_kwargs={
            'model_size': args.stt_model_size,
            'device': args.stt_device,
            'language': args.stt_language
        }
    )
    
    translation_handler = GoogleTranslationHandler(
        stop_event,
        queue_in=text_output_queue,
        queue_out=translation_output_queue,
        setup_kwargs={
            'source_lang': args.translation_source_lang,
            'target_lang': args.translation_target_lang,
            'service': args.translation_service
        }
    )
    
    tts_handler = GTTSHandler(
        stop_event,
        queue_in=translation_output_queue,
        queue_out=audio_output_queue,
        setup_kwargs={
            'language': args.tts_language,
            'slow': args.tts_slow,
            'service': args.tts_service
        }
    )
    
    return ThreadManager([stt_handler, translation_handler, tts_handler])


def main():
    """Main function"""
    args = parse_arguments()
    
    setup_logger(args.log_level)
    
    queues_and_events = initialize_queues_and_events()
    
    pipeline_manager = build_pipeline(args, queues_and_events)
    
    try:
        # If input file is provided, process it
        if args.input_file:
            logger.info(f"Processing input file: {args.input_file}")
            queues_and_events["audio_input_queue"].put(args.input_file)
            
            # Start pipeline
            pipeline_manager.start()
            
            # Get result from output queue
            result = queues_and_events["audio_output_queue"].get()
            if result != b"END":
                logger.info(f"Translation completed. Output: {result}")
                if args.output_file:
                    import shutil
                    shutil.copy2(result, args.output_file)
                    logger.info(f"Output saved to: {args.output_file}")
        else:
            # Interactive mode
            logger.info("Starting interactive mode...")
            print("=== Speech Translation Pipeline ===")
            print("Enter audio file path (or 'quit' to exit):")
            
            while True:
                audio_path = input("> ").strip()
                if audio_path.lower() == 'quit':
                    break
                
                if not os.path.exists(audio_path):
                    print(f"Error: File {audio_path} not found!")
                    continue
                
                logger.info(f"Processing: {audio_path}")
                queues_and_events["audio_input_queue"].put(audio_path)
                
                # Start pipeline
                pipeline_manager.start()
                
                # Get result
                result = queues_and_events["audio_output_queue"].get()
                if result != b"END":
                    print(f"Translation completed. Output: {result}")
                else:
                    print("Translation failed.")
                
                # Reset queues for next iteration
                queues_and_events = initialize_queues_and_events()
                pipeline_manager = build_pipeline(args, queues_and_events)
    
    except KeyboardInterrupt:
        logger.info("Interrupted by user")
        pipeline_manager.stop()
    except Exception as e:
        logger.error(f"Error in main: {e}")
        pipeline_manager.stop()


if __name__ == "__main__":
    main()

