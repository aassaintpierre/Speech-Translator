@echo off
echo ========================================
echo Speech Translation Pipeline - Installation
echo ========================================
echo.
echo This script will help you install and test the refactored pipeline.
echo.

:check_python
echo Checking for Python installation...
python --version >nul 2>&1
if %errorlevel% equ 0 (
    echo ✅ Python is installed
    python --version
    goto install_deps
) else (
    echo ❌ Python is not installed or not in PATH
    echo.
    echo Please install Python 3.8+ from: https://python.org
    echo Make sure to check "Add Python to PATH" during installation
    echo.
    echo After installing Python, run this script again.
    pause
    exit /b 1
)

:install_deps
echo.
echo Installing Python dependencies...
pip install -r requirements.txt
if %errorlevel% equ 0 (
    echo ✅ Dependencies installed successfully
) else (
    echo ❌ Failed to install dependencies
    echo Please check your internet connection and try again
    pause
    exit /b 1
)

:test_pipeline
echo.
echo Testing the pipeline...
python test_pipeline.py
if %errorlevel% equ 0 (
    echo ✅ All tests passed!
    goto demo
) else (
    echo ❌ Some tests failed
    echo Please check the error messages above
    pause
    exit /b 1
)

:demo
echo.
echo ========================================
echo Demo - Speech Translation Pipeline
echo ========================================
echo.
echo The pipeline is ready to use! Here are some examples:
echo.
echo 1. Basic usage:
echo    python speech_translator_new.py --input-file input.wav --output-file output.mp3
echo.
echo 2. Custom settings:
echo    python speech_translator_new.py ^
echo        --input-file input.wav ^
echo        --output-file output.mp3 ^
echo        --stt-model-size small ^
echo        --translation-target-lang fr ^
echo        --tts-language fr
echo.
echo 3. Interactive mode:
echo    python speech_translator_new.py
echo.
echo ========================================
echo Installation Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Prepare an audio file (WAV, MP3, etc.)
echo 2. Run the pipeline with your audio file
echo 3. Check the output audio file
echo.
echo For help, run: python speech_translator_new.py --help
echo.
pause

