from dataclasses import dataclass


@dataclass
class GoogleTranslationArguments:
    """Arguments for Google Translation handler"""
    translation_source_lang: str = "auto"  # auto-detect
    translation_target_lang: str = "en"
    translation_service: str = "google"  # google, deep_translator

