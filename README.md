<<<<<<< HEAD
# Speech Translation Pipeline

A complete speech translation tool that takes audio input, converts it to text, translates to a desired language, and converts the translated text back to audio.

## Features

- **Audio Input**: Supports multiple audio formats (WAV, MP3, M4A, etc.)
- **Speech Recognition**: Uses OpenAI's Whisper for accurate transcription
- **Translation**: Supports 100+ languages using Google Translate
- **Text-to-Speech**: Converts translated text back to audio
- **Error Handling**: Robust error handling and validation
- **Modular Design**: Easy to use and extend

## Installation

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

Or install manually:
```bash
pip install openai-whisper gTTS deep-translator soundfile numpy torch torchaudio
```

## Usage

### Interactive Mode

Run the main script for an interactive experience:

```bash
python speech_translator.py
```

The script will prompt you for:
1. Path to your audio file
2. Target language code (e.g., 'en', 'es', 'fr', 'de')
3. Source language (or 'auto' for auto-detection)
4. Output file path (optional)

### Programmatic Usage

```python
from speech_translator import SpeechTranslator

# Initialize translator
translator = SpeechTranslator(whisper_model="base")

# Complete pipeline
result = translator.process_audio_file(
    audio_path="input.wav",
    target_language="es",  # Spanish
    source_language="auto",
    output_path="output.mp3"
)

if result:
    print(f"Original: {result['original_text']}")
    print(f"Translated: {result['translated_text']}")
    print(f"Audio saved: {result['output_audio']}")
```

### Step-by-Step Usage

```python
# Step 1: Audio to Text
text = translator.audio_to_text("input.wav")

# Step 2: Translate
translated = translator.translate_text(text, "fr", "en")

# Step 3: Text to Audio
translator.text_to_audio(translated, "output.mp3", "fr")
```

## Supported Languages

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

## Whisper Models

Choose the Whisper model based on your needs:

- `tiny`: Fastest, least accurate
- `base`: Good balance of speed and accuracy (default)
- `small`: More accurate, slower
- `medium`: Even more accurate
- `large`: Most accurate, slowest

```python
translator = SpeechTranslator(whisper_model="small")
```

## Examples

### Example 1: English to Spanish

```python
result = translator.process_audio_file(
    audio_path="english_speech.wav",
    target_language="es",
    output_path="spanish_output.mp3"
)
```

### Example 2: Auto-detect to French

```python
result = translator.process_audio_file(
    audio_path="unknown_language.wav",
    target_language="fr",
    source_language="auto"
)
```

### Example 3: Batch Processing

```python
audio_files = ["file1.wav", "file2.mp3", "file3.m4a"]
languages = ["es", "fr", "de"]

for audio_file, lang in zip(audio_files, languages):
    result = translator.process_audio_file(
        audio_path=audio_file,
        target_language=lang,
        output_path=f"output_{lang}.mp3"
    )
```

## File Structure

```
speech_translator/
├── translator_core/            # Modular core
│   ├── __init__.py
│   ├── asr_whisper.py         # ASR (Whisper)
│   ├── translator_google.py   # Translation (Google)
│   └── tts_gtts.py            # TTS (gTTS)
├── speech_translator.py        # Public API and CLI using core pipeline
├── requirements.txt            # Python dependencies
├── example_usage.py            # Usage examples
└── README.md                   # This file
```

## Troubleshooting

### Common Issues

1. **FFmpeg not found**
   - Install FFmpeg following the installation instructions above

2. **Whisper model download fails**
   - Check your internet connection
   - Try using a smaller model (e.g., "tiny" instead of "base")

3. **Audio file not supported**
   - Convert your audio to WAV or MP3 format
   - Use the `convert_audio_format()` method

4. **Translation fails**
   - Check if the language code is valid
   - Ensure you have internet connection for Google Translate

### Error Messages

- `"Error loading Whisper model"`: Check internet connection and try again
- `"Error transcribing audio"`: Audio file might be corrupted or unsupported
- `"Error translating text"`: Check language codes and internet connection
- `"Error converting text to audio"`: Check language code and file permissions

## Performance Tips

1. **Use smaller Whisper models** for faster processing
2. **Convert audio to WAV format** for better compatibility
3. **Use shorter audio files** for quicker processing
4. **Batch process** multiple files for efficiency

## Contributing

Feel free to contribute by:
- Reporting bugs
- Suggesting new features
- Improving documentation
- Adding support for more languages

## License

This project is open source and available under the MIT License.
=======
# Speech Translation Pipeline

A complete speech translation tool that takes audio input, converts it to text, translates to a desired language, and converts the translated text back to audio.

## Features

- **Audio Input**: Supports multiple audio formats (WAV, MP3, M4A, etc.)
- **Speech Recognition**: Uses OpenAI's Whisper for accurate transcription
- **Translation**: Supports 100+ languages using Google Translate
- **Text-to-Speech**: Converts translated text back to audio
- **Error Handling**: Robust error handling and validation
- **Modular Design**: Easy to use and extend

## Installation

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

Or install manually:
```bash
pip install openai-whisper gTTS deep-translator soundfile numpy torch torchaudio
```

## Usage

### Interactive Mode

Run the main script for an interactive experience:

```bash
python speech_translator.py
```

The script will prompt you for:
1. Path to your audio file
2. Target language code (e.g., 'en', 'es', 'fr', 'de')
3. Source language (or 'auto' for auto-detection)
4. Output file path (optional)

### Programmatic Usage

```python
from speech_translator import SpeechTranslator

# Initialize translator
translator = SpeechTranslator(whisper_model="base")

# Complete pipeline
result = translator.process_audio_file(
    audio_path="input.wav",
    target_language="es",  # Spanish
    source_language="auto",
    output_path="output.mp3"
)

if result:
    print(f"Original: {result['original_text']}")
    print(f"Translated: {result['translated_text']}")
    print(f"Audio saved: {result['output_audio']}")
```

### Step-by-Step Usage

```python
# Step 1: Audio to Text
text = translator.audio_to_text("input.wav")

# Step 2: Translate
translated = translator.translate_text(text, "fr", "en")

# Step 3: Text to Audio
translator.text_to_audio(translated, "output.mp3", "fr")
```

## Supported Languages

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

## Whisper Models

Choose the Whisper model based on your needs:

- `tiny`: Fastest, least accurate
- `base`: Good balance of speed and accuracy (default)
- `small`: More accurate, slower
- `medium`: Even more accurate
- `large`: Most accurate, slowest

```python
translator = SpeechTranslator(whisper_model="small")
```

## Examples

### Example 1: English to Spanish

```python
result = translator.process_audio_file(
    audio_path="english_speech.wav",
    target_language="es",
    output_path="spanish_output.mp3"
)
```

### Example 2: Auto-detect to French

```python
result = translator.process_audio_file(
    audio_path="unknown_language.wav",
    target_language="fr",
    source_language="auto"
)
```

### Example 3: Batch Processing

```python
audio_files = ["file1.wav", "file2.mp3", "file3.m4a"]
languages = ["es", "fr", "de"]

for audio_file, lang in zip(audio_files, languages):
    result = translator.process_audio_file(
        audio_path=audio_file,
        target_language=lang,
        output_path=f"output_{lang}.mp3"
    )
```

## File Structure

```
speech_translator/
├── speech_translator.py    # Main translator class
├── requirements.txt        # Python dependencies
├── example_usage.py        # Usage examples
├── README.md              # This file
└── input_audio.wav        # Your audio files
```

## Troubleshooting

### Common Issues

1. **FFmpeg not found**
   - Install FFmpeg following the installation instructions above

2. **Whisper model download fails**
   - Check your internet connection
   - Try using a smaller model (e.g., "tiny" instead of "base")

3. **Audio file not supported**
   - Convert your audio to WAV or MP3 format
   - Use the `convert_audio_format()` method

4. **Translation fails**
   - Check if the language code is valid
   - Ensure you have internet connection for Google Translate

### Error Messages

- `"Error loading Whisper model"`: Check internet connection and try again
- `"Error transcribing audio"`: Audio file might be corrupted or unsupported
- `"Error translating text"`: Check language codes and internet connection
- `"Error converting text to audio"`: Check language code and file permissions

## Performance Tips

1. **Use smaller Whisper models** for faster processing
2. **Convert audio to WAV format** for better compatibility
3. **Use shorter audio files** for quicker processing
4. **Batch process** multiple files for efficiency

## Contributing

Feel free to contribute by:
- Reporting bugs
- Suggesting new features
- Improving documentation
- Adding support for more languages

## License

This project is open source and available under the MIT License.

