"""Abstract base contract for a tonelayer language adapter.

To add support for a new tonal language (e.g. Yoruba, Ewe, Gungbe, Igbo,
Vietnamese, Mandarin), subclass `LanguageAdapter` and implement at minimum
`lang_code`, `lang_name`, and `syllabify()`. Lexicon, context rules, and
acoustic F0 overrides can be added incrementally.
"""

from __future__ import annotations

import json
import unicodedata
from abc import ABC, abstractmethod
from pathlib import Path

from tonelayer.core.audio_f0 import default_classify_f0
from tonelayer.core.unicode_tones import (
    DEFAULT_COMBINING_TONES,
    DEFAULT_WORD_RE,
    clean_stray_diacritics,
    strip_combining_marks,
)
from tonelayer.models import ContextResolution, GraphicSyllable


class LanguageAdapter(ABC):
    """Pluggable interface for supporting any tonal language."""

    # --- Required metadata ---
    lang_code: str = ""
    lang_name: str = ""
    aliases: tuple[str, ...] = ()

    # --- Tone inventory and orthographic conventions ---
    tone_names: dict[str, str] = {
        "H": "high",
        "L": "low",
        "LH": "rising",
        "HL": "falling",
        "M": "mid",
    }
    combining_tone_map: dict[str, str] = DEFAULT_COMBINING_TONES

    # Candidate tones reported for an unmarked OOV vowel (e.g. ("L", "M") in Fon, ("M",) in Yoruba)
    unmarked_candidates: tuple[str, ...] = ("L", "M")

    # Fallback tone used only when --fallback-unmarked is explicitly enabled
    default_unmarked_tone: str = "L"

    # Tone assigned to an unmarked syllable inside a canonical lexicon entry
    canonical_unmarked_tone: str = "L"

    # --- Preprocessing & tokenization ---

    def clean_text(self, text: str) -> str:
        """Normalize text prior to tokenization (e.g. stray spaces before combining marks)."""
        return clean_stray_diacritics(text)

    def tokenize(self, text: str) -> list[str]:
        """Split a cleaned transcription into lexical tokens."""
        return DEFAULT_WORD_RE.findall(text)

    def normalize_key(self, word: str) -> str:
        """Tone-stripped lookup key used by the lexicon and context rules."""
        return strip_combining_marks(word)

    # --- Layer 1: Graphic syllabification (required) ---

    @abstractmethod
    def syllabify(self, word: str) -> list[GraphicSyllable]:
        """Split a word into syllables / tone-bearing units (TBUs)."""

    def canonical_tones(self, canonical_word: str) -> list[str]:
        """Extract the tone sequence of a canonical lexicon entry."""
        return [
            s.graphic_tone if s.graphic_tone is not None else self.canonical_unmarked_tone
            for s in self.syllabify(canonical_word)
        ]

    # --- Layer 2: Unambiguous lexicon (optional) ---

    def build_default_lexicon(self) -> dict[str, str]:
        """Return the built-in {normalized_key: canonical_form} dictionary."""
        return {}

    def load_external_lexicon(self, path: Path) -> dict[str, str]:
        """Load a custom lexicon file (.json or .tsv/.txt) normalized for this language."""
        extra: dict[str, str] = {}
        raw = path.read_text(encoding="utf-8").strip()
        if not raw:
            return extra

        if path.suffix.lower() == ".json":
            data = json.loads(raw)
            if isinstance(data, dict):
                for k, v in data.items():
                    canonical = unicodedata.normalize("NFC", str(v).strip().lower())
                    extra[self.normalize_key(str(k) or canonical)] = canonical
            elif isinstance(data, list):
                for item in data:
                    canonical = unicodedata.normalize("NFC", str(item).strip().lower())
                    if canonical:
                        extra[self.normalize_key(canonical)] = canonical
            return extra

        for line in raw.splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split("\t")
            canonical = unicodedata.normalize("NFC", parts[-1].strip().lower())
            key = self.normalize_key(parts[0]) if len(parts) >= 2 else self.normalize_key(canonical)
            if canonical:
                extra[key] = canonical
        return extra

    def lookup_lexicon(self, word: str, lexicon: dict[str, str]) -> str | None:
        """Look up a word in the lexicon (override to support productive morphology)."""
        return lexicon.get(self.normalize_key(word))

    # --- Layer 2b: Ambiguous pairs/triplets & context rules (optional) ---

    def is_ambiguous(self, base: str) -> bool:
        """Return True if the tone-stripped base belongs to a tonal minimal pair/triplet."""
        return False

    def ambiguous_forms(self, base: str) -> tuple[str, ...]:
        """Return the candidate canonical forms for an ambiguous base."""
        return ()

    def resolve_context(
        self,
        tokens: list[str],
        bases: list[str],
        index: int,
        *,
        text: str,
    ) -> ContextResolution | None:
        """Disambiguate tokens[index] using surrounding context, or return None."""
        return None

    # --- Layer 3: Acoustic F0 & convention detection (overridable) ---

    def classify_f0(self, f0_median_st: float, slope_st: float) -> str:
        """Map an F0 measurement (relative semitones + slope) to a tone label."""
        return default_classify_f0(f0_median_st, slope_st)

    def is_audio_text_conflict(self, text_tone: str | None, audio_tone: str | None) -> bool:
        """Return True when a text-resolved tone strongly contradicts an acoustic F0 tone."""
        if text_tone is None or audio_tone is None or text_tone == audio_tone:
            return False
        return True

    def detect_convention(self, syllables: list[GraphicSyllable]) -> str:
        """Estimate the orthographic marking convention used in an utterance."""
        if not syllables:
            return "undetermined"
        explicit_low = sum(1 for s in syllables if s.explicit and s.graphic_tone == "L")
        unmarked = sum(1 for s in syllables if not s.explicit)
        if explicit_low == 0 and unmarked > 0:
            return "practical_unmarked_low"
        if explicit_low > 0 and unmarked == 0:
            return "full_marking"
        if explicit_low >= max(3, unmarked):
            return "full_or_mixed"
        return "practical_with_distinctive_graves"
