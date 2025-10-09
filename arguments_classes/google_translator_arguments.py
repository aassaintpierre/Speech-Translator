from dataclasses import dataclass, field
from typing import Optional


@dataclass
class GoogleTranslatorArguments:
    """Arguments for Google Translator handler."""
    translator_source_language: str = field(default="auto", metadata={"help": "Source language or 'auto' for auto-detection"})
    translator_target_language: str = field(default="en", metadata={"help": "Target language code"})
    translator_service_url: Optional[str] = field(default=None, metadata={"help": "Custom Google Translate service URL"})

