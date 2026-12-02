"""Typed data models: a rule, a syllable as written, and its tonal annotation."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True)
class Rule:
    """One linguistic rule of a language adapter, with the reference that supports it."""

    id: str
    kind: str  # "syllable", "tone" (reading of the orthography) or "surface" (pronounced tone)
    statement: str
    reference: str
    experimental: bool = False

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "kind": self.kind,
            "statement": self.statement,
            "reference": self.reference,
            "experimental": self.experimental,
        }


@dataclass(frozen=True)
class GraphicSyllable:
    """A syllable as written: its text, its vowel and the tone mark it carries, if any."""

    syllable: str
    vowel: str
    graphic_tone: str | None
    explicit: bool
    depressor: bool = False


@dataclass
class SyllableAnnotation:
    """Tone of one syllable and the rules that produced it."""

    syllable: str
    vowel: str
    depressor: bool
    written: str | None  # tone read from the accent, None when the vowel carries no accent
    tone: str
    rules: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "syllable": self.syllable,
            "vowel": self.vowel,
            "depressor": self.depressor,
            "written": self.written,
            "tone": self.tone,
            "rules": self.rules,
        }


@dataclass
class WordAnnotation:
    word: str
    syllables: list[SyllableAnnotation] = field(default_factory=list)

    @property
    def tones(self) -> list[str]:
        return [s.tone for s in self.syllables]

    @property
    def profile(self) -> str:
        return "-".join(self.tones)

    def to_dict(self) -> dict[str, Any]:
        return {
            "word": self.word,
            "profile": self.profile,
            "syllables": [s.to_dict() for s in self.syllables],
        }


@dataclass
class UtteranceAnnotation:
    lang: str
    text: str
    words: list[WordAnnotation]
    level: str = "written"  # "written" or "surface"
    entry_id: str | None = None

    @property
    def tones(self) -> list[str]:
        return [s.tone for w in self.words for s in w.syllables]

    @property
    def profile(self) -> str:
        """Tones of the utterance: syllables joined by '-', words by a space."""
        return " ".join(w.profile for w in self.words if w.profile)

    def to_dict(self) -> dict[str, Any]:
        data: dict[str, Any] = {}
        if self.entry_id is not None:
            data["id"] = self.entry_id
        data.update(
            lang=self.lang,
            text=self.text,
            level=self.level,
            tones=self.profile,
            words=[w.to_dict() for w in self.words],
        )
        return data
