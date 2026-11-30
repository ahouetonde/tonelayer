"""tonelayer: text-to-tones extraction and normalization for tonal languages."""

from tonelayer.adapters.base import LanguageAdapter
from tonelayer.adapters.registry import get_adapter, list_adapters, register_adapter
from tonelayer.core.pipeline import ToneAnnotator
from tonelayer.models import (
    ContextResolution,
    GraphicSyllable,
    SyllableAnnotation,
    TTSQualityReport,
    UtteranceAnnotation,
    WordAnnotation,
)

__version__ = "0.1.0"

__all__ = [
    "__version__",
    "ToneAnnotator",
    "LanguageAdapter",
    "get_adapter",
    "list_adapters",
    "register_adapter",
    "ContextResolution",
    "GraphicSyllable",
    "SyllableAnnotation",
    "WordAnnotation",
    "TTSQualityReport",
    "UtteranceAnnotation",
]
