# Speech Translation Pipeline - Refactored Version

A complete speech translation tool that takes audio input, converts it to text, translates to a desired language, and converts the translated text back to audio. This version has been refactored based on the `speech-to-speech-main` architecture for better modularity and extensibility.

## 🚀 Key Features

- **Modular Architecture**: Separate, reusable components for STT, Translation, and TTS
- **Thread-based Pipeline**: Efficient processing using queues and threads
- **Multiple STT Options**: Whisper-based speech recognition
- **Translation Support**: Google Translate integration
- **TTS Integration**: Google Text-to-Speech
- **Socket Support**: Ready for network-based audio streaming
- **Comprehensive Logging**: Debug and monitor the pipeline
- **Cross-platform**: Works on Windows, macOS, and Linux
- **Extensible**: Easy to add new services and components

## 📁 Project Structure

```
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
```

## 🛠️ Installation

### Prerequisites

1. **Python 3.8+** installed on your system
2. **FFmpeg** installed for audio processing

### Install FFmpeg

**Windows:**
```bash
# Using chocolatey
choco install ffmpeg

# Or download from https://ffmpeg.org/download.html
```

**macOS:**
```bash
brew install ffmpeg
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt update
sudo apt install ffmpeg
```

### Install Python Dependencies

```bash
pip install -r requirements.txt
```

## 🚀 Usage

### Command Line Usage

**Basic usage:**
```bash
python speech_translator_new.py --input-file input.wav --output-file output.mp3
```

**Custom settings:**
```bash
python speech_translator_new.py \
    --input-file input.wav \
    --output-file output.mp3 \
    --stt-model-size small \
    --translation-target-lang fr \
    --tts-language fr
```

**Interactive mode:**
```bash
python speech_translator_new.py
```

### Programmatic Usage

```python
from s2s_pipeline import build_pipeline, initialize_queues_and_events
import argparse

# Create arguments
args = argparse.Namespace(
    stt_model_size='base',
    stt_device='cpu',
    stt_language=None,
    translation_source_lang='auto',
    translation_target_lang='es',
    translation_service='google',
    tts_language='es',
    tts_slow=False,
    tts_service='gtts',
    log_level='info'
)

# Create pipeline
queues = initialize_queues_and_events()
pipeline = build_pipeline(args, queues)

# Process audio file
queues['audio_input_queue'].put('input.wav')
pipeline.start()

# Get result
result = queues['audio_output_queue'].get()
print(f"Output audio: {result}")
```

### Individual Component Usage

```python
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
```

## ⚙️ Configuration Options

### STT Options
- `--stt-model-size`: Whisper model size (`tiny`, `base`, `small`, `medium`, `large`)
- `--stt-device`: Device to use (`cpu`, `cuda`, `mps`)
- `--stt-language`: Language for STT (auto-detect if not specified)

### Translation Options
- `--translation-source-lang`: Source language (`auto` for auto-detection)
- `--translation-target-lang`: Target language
- `--translation-service`: Translation service (`google`)

### TTS Options
- `--tts-language`: Language for TTS
- `--tts-slow`: Use slow TTS
- `--tts-service`: TTS service (`gtts`)

### General Options
- `--mode`: Pipeline mode (`local`, `socket`)
- `--device`: Common device for all components
- `--log-level`: Logging level (`debug`, `info`, `warning`, `error`)

## 🧪 Testing

Run the test suite to verify everything is working:

```bash
python test_pipeline.py
```

## 📊 Supported Languages

The tool supports 100+ languages. Here are some common ones:

| Code | Language |
|------|----------|
| `en` | English |
| `es` | Spanish |
| `fr` | French |
| `de` | German |
| `it` | Italian |
| `pt` | Portuguese |
| `ru` | Russian |
| `ja` | Japanese |
| `ko` | Korean |
| `zh` | Chinese |
| `ar` | Arabic |
| `hi` | Hindi |
| `ht` | Haitian Creole |

## 🔧 Architecture Details

### BaseHandler
All pipeline components inherit from `BaseHandler`, which provides:
- Queue-based input/output handling
- Thread management
- Error handling and logging
- Resource cleanup

### Pipeline Flow
1. **Audio Input** → STT Handler → **Text Output**
2. **Text Input** → Translation Handler → **Translated Text**
3. **Translated Text** → TTS Handler → **Audio Output**

### Thread Management
- Each component runs in its own thread
- Queues handle data flow between components
- Proper cleanup and shutdown handling

## 🚀 Migration from Old Version

### Old Usage:
```python
from speech_translator import SpeechTranslator

translator = SpeechTranslator(whisper_model="base")
result = translator.process_audio_file(
    audio_path="input.wav",
    target_language="es",
    output_path="output.mp3"
)
```

### New Usage:
```bash
python speech_translator_new.py --input-file input.wav --output-file output.mp3 --translation-target-lang es
```

## 🐛 Troubleshooting

### Common Issues

1. **Python not found**
   - Install Python 3.8+ and add it to PATH

2. **FFmpeg not found**
   - Install FFmpeg following the installation instructions

3. **Import errors**
   - Run `pip install -r requirements.txt`
   - Check Python version compatibility

4. **Audio file issues**
   - Ensure audio file exists and is readable
   - Convert to supported format (WAV, MP3)

### Error Messages

- `"Error loading Whisper model"`: Check internet connection and try again
- `"Error transcribing audio"`: Audio file might be corrupted or unsupported
- `"Error translating text"`: Check language codes and internet connection
- `"Error converting text to audio"`: Check language code and file permissions

## 🤝 Contributing

Feel free to contribute by:
- Reporting bugs
- Suggesting new features
- Improving documentation
- Adding support for more languages
- Adding new STT/TTS/Translation services

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- Based on the architecture of [speech-to-speech-main](https://github.com/andimarafioti/speech-to-speech-main)
- Uses OpenAI's Whisper for speech recognition
- Uses Google Translate for translation
- Uses Google Text-to-Speech for audio generation

