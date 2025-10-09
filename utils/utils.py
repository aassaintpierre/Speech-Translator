import os
import tempfile
import subprocess
import logging
from pathlib import Path
from typing import Optional

logger = logging.getLogger(__name__)


def convert_audio_format(input_path: str, output_path: str, target_format: str = 'wav') -> bool:
    """
    Convert audio file to different format using ffmpeg
    
    Args:
        input_path (str): Input audio file path
        output_path (str): Output audio file path
        target_format (str): Target format (wav, mp3, etc.)
        
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        cmd = [
            'ffmpeg', '-i', input_path, 
            '-y',  # Overwrite output file
            output_path
        ]
        subprocess.run(cmd, check=True, capture_output=True)
        logger.info(f"Audio converted to {target_format}")
        return True
    except subprocess.CalledProcessError as e:
        logger.error(f"Error converting audio format: {e}")
        return False
    except FileNotFoundError:
        logger.error("FFmpeg not found. Please install FFmpeg.")
        return False


def create_temp_file(suffix: str = '.wav') -> str:
    """
    Create a temporary file and return its path
    
    Args:
        suffix (str): File suffix
        
    Returns:
        str: Path to temporary file
    """
    temp_file = tempfile.NamedTemporaryFile(suffix=suffix, delete=False)
    temp_file.close()
    return temp_file.name


def cleanup_temp_file(file_path: str) -> None:
    """
    Clean up temporary file
    
    Args:
        file_path (str): Path to temporary file
    """
    try:
        if os.path.exists(file_path):
            os.unlink(file_path)
            logger.debug(f"Cleaned up temporary file: {file_path}")
    except Exception as e:
        logger.warning(f"Could not clean up temporary file {file_path}: {e}")


def ensure_directory_exists(directory_path: str) -> None:
    """
    Ensure that a directory exists, create it if it doesn't
    
    Args:
        directory_path (str): Path to directory
    """
    Path(directory_path).mkdir(parents=True, exist_ok=True)


def get_file_extension(file_path: str) -> str:
    """
    Get file extension from file path
    
    Args:
        file_path (str): Path to file
        
    Returns:
        str: File extension (without dot)
    """
    return Path(file_path).suffix.lower().lstrip('.')


def is_audio_file(file_path: str) -> bool:
    """
    Check if file is an audio file based on extension
    
    Args:
        file_path (str): Path to file
        
    Returns:
        bool: True if audio file, False otherwise
    """
    audio_extensions = {'wav', 'mp3', 'm4a', 'flac', 'ogg', 'aac', 'wma'}
    return get_file_extension(file_path) in audio_extensions


def validate_audio_file(file_path: str) -> bool:
    """
    Validate that audio file exists and is readable
    
    Args:
        file_path (str): Path to audio file
        
    Returns:
        bool: True if valid, False otherwise
    """
    if not os.path.exists(file_path):
        logger.error(f"Audio file does not exist: {file_path}")
        return False
    
    if not is_audio_file(file_path):
        logger.error(f"File is not a recognized audio format: {file_path}")
        return False
    
    return True


def int2float(sound):
    """
    Convert int16 audio to float32
    
    Args:
        sound: int16 audio data
        
    Returns:
        float32 audio data
    """
    abs_max = np.abs(sound).max()
    sound = sound.astype('float32')
    if abs_max > 0:
        sound *= 1/abs_max
    sound = sound.squeeze()  # depends on the use case
    return sound
