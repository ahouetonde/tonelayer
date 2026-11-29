"""tonelayer: multi-layer tonal annotation and TTS dataset QA for tonal languages."""

from tonelayer.adapters.base import LanguageAdapter
from tonelayer.adapters.registry import get_adapter, list_adapters, register_adapter
from tonelayer.core.audio_f0 import AudioToneAnalyzer, load_alignments
from tonelayer.core.pipeline import ToneAnnotator
from tonelayer.models import (
    AudioToneMeasurement,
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
    "AudioToneAnalyzer",
    "load_alignments",
    "AudioToneMeasurement",
    "ContextResolution",
    "GraphicSyllable",
    "SyllableAnnotation",
    "WordAnnotation",
    "TTSQualityReport",
    "UtteranceAnnotation",
]
