"""Contract of a language adapter: a set of linguistic rules, nothing else.

An adapter states how the orthography of a language is cut into syllables, which
tone each accent writes, and which tone a vowel without accent carries. It may
also state rules that derive the pronounced tone from the written one. It holds
no word list: the tone of a word comes from the text, not from a dictionary.
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from tonelayer.core.unicode_tones import (
    DEFAULT_COMBINING_TONES,
    DEFAULT_WORD_RE,
    clean_stray_diacritics,
)
from tonelayer.models import GraphicSyllable, Rule, SyllableAnnotation


class LanguageAdapter(ABC):
    lang_code: str = ""
    lang_name: str = ""
    aliases: tuple[str, ...] = ()

    tone_names: dict[str, str] = {
        "H": "high",
        "L": "low",
        "LH": "rising",
        "HL": "falling",
        "M": "mid",
    }
    # Unicode combining mark -> tone code
    combining_tone_map: dict[str, str] = DEFAULT_COMBINING_TONES
    # Tone code -> id of the rule that reads this accent
    mark_rules: dict[str, str] = {}
    # Tone of a vowel that carries no accent, and the rule that says so. None when the
    # orthography does not settle it: the tool then answers "?" instead of guessing.
    unmarked_tone: str | None = None
    unmarked_rule: str = ""
    # Regional varieties accepted by apply_surface_rules
    varieties: tuple[str, ...] = ()
    # Every rule the adapter applies, in order
    rules: tuple[Rule, ...] = ()

    def clean_text(self, text: str) -> str:
        return clean_stray_diacritics(text)

    def tokenize(self, text: str) -> list[str]:
        return DEFAULT_WORD_RE.findall(text)

    @abstractmethod
    def syllabify(self, word: str) -> list[GraphicSyllable]:
        """Cut a word into syllables and read the accent of each vowel."""

    def apply_surface_rules(
        self,
        words: list[list[SyllableAnnotation]],
        *,
        variety: str | None = None,
    ) -> None:
        """Turn written tones into pronounced tones, in place. Default: no rule."""
        return None
