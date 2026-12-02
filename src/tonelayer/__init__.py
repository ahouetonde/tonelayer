"""tonelayer: text in, tones out, with the rules of the language in between."""

from tonelayer.adapters.base import LanguageAdapter
from tonelayer.adapters.registry import get_adapter, list_adapters, register_adapter
from tonelayer.core.pipeline import ToneAnnotator
from tonelayer.models import (
    GraphicSyllable,
    Rule,
    SyllableAnnotation,
    UtteranceAnnotation,
    WordAnnotation,
)

__version__ = "0.2.0"


def tones(text: str, lang: str = "fon", *, surface: bool = False, variety: str | None = None) -> str:
    """Return the tone string of a text, for instance 'L-L-H L-LH-L-H H'."""
    return ToneAnnotator(lang, surface=surface, variety=variety).tones(text)


__all__ = [
    "__version__",
    "tones",
    "ToneAnnotator",
    "LanguageAdapter",
    "get_adapter",
    "list_adapters",
    "register_adapter",
    "Rule",
    "GraphicSyllable",
    "SyllableAnnotation",
    "WordAnnotation",
    "UtteranceAnnotation",
]
