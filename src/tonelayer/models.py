"""Typed data models for multi-layer tonal annotation and TTS dataset QA."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True)
class GraphicSyllable:
    """Raw surface-orthography representation of a syllable / tone-bearing unit (TBU)."""

    syllable: str
    vowel: str
    graphic_tone: str | None
    explicit: bool
    depressor: bool = False


@dataclass(frozen=True)
class ContextResolution:
    """Result returned by a contextual disambiguation rule."""

    form: str
    rule: str
    confidence: str = "high"


@dataclass
class AudioToneMeasurement:
    """Speaker-normalized F0 measurement (in semitones) over a syllable interval."""

    audio_tone: str | None
    f0_median_st: float | None
    slope_st: float | None
    start_s: float
    end_s: float
    voiced: bool

    def to_dict(self) -> dict[str, Any]:
        return {
            "audio_tone": self.audio_tone,
            "f0_median_st": round(self.f0_median_st, 2) if self.f0_median_st is not None else None,
            "slope_st": round(self.slope_st, 2) if self.slope_st is not None else None,
            "start_s": round(self.start_s, 3),
            "end_s": round(self.end_s, 3),
            "voiced": self.voiced,
        }


@dataclass
class SyllableAnnotation:
    """Complete tonal annotation of a single syllable after layer fusion."""

    syllable: str
    vowel: str
    depressor: bool
    graphic_tone: str | None
    explicit: bool
    tone: str | None
    tone_name: str | None
    source: str
    confidence: str
    accent_restored: bool = False
    conflict: bool = False
    expected_tone: str | None = None
    rule: str | None = None
    candidates: list[str] | None = None
    audio: AudioToneMeasurement | None = None
    audio_conflict: bool = False

    def to_dict(self) -> dict[str, Any]:
        data: dict[str, Any] = {
            "syllable": self.syllable,
            "vowel": self.vowel,
            "depressor": self.depressor,
            "graphic_tone": self.graphic_tone,
            "explicit": self.explicit,
            "tone": self.tone,
            "tone_name": self.tone_name,
            "source": self.source,
            "confidence": self.confidence,
            "accent_restored": self.accent_restored,
            "conflict": self.conflict,
        }
        if self.expected_tone is not None:
            data["expected_tone"] = self.expected_tone
        if self.rule is not None:
            data["rule"] = self.rule
        if self.candidates is not None:
            data["candidates"] = self.candidates
        if self.audio is not None:
            data["audio"] = self.audio.to_dict()
        if self.audio_conflict:
            data["audio_conflict"] = True
        return data


@dataclass
class WordAnnotation:
    """Aggregated tonal annotation at the word level."""

    word: str
    normalized_form: str
    status: str
    syllables: list[SyllableAnnotation] = field(default_factory=list)

    @property
    def tones(self) -> list[str | None]:
        return [s.tone for s in self.syllables]

    @property
    def profile(self) -> str:
        return "-".join(t if t is not None else "?" for t in self.tones)

    def to_dict(self) -> dict[str, Any]:
        return {
            "word": self.word,
            "normalized_form": self.normalized_form,
            "status": self.status,
            "syllables": [s.to_dict() for s in self.syllables],
            "tones": self.tones,
            "profile": self.profile,
        }


@dataclass
class TTSQualityReport:
    """Quality-assurance metrics for filtering and auditing a TTS dataset utterance."""

    syllable_count: int
    resolved_count: int
    unresolved_count: int
    resolution_rate: float
    unmarked_vowel_count: int
    unmarked_resolved_count: int
    accents_restored_count: int
    conflict_count: int
    tts_ready: bool
    detected_convention: str
    oov_words: list[str] = field(default_factory=list)
    conflicts: list[dict[str, Any]] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "syllable_count": self.syllable_count,
            "resolved_count": self.resolved_count,
            "unresolved_count": self.unresolved_count,
            "resolution_rate": self.resolution_rate,
            "unmarked_vowel_count": self.unmarked_vowel_count,
            "unmarked_resolved_count": self.unmarked_resolved_count,
            "accents_restored_count": self.accents_restored_count,
            "conflict_count": self.conflict_count,
            "tts_ready": self.tts_ready,
            "detected_convention": self.detected_convention,
            "oov_words": self.oov_words,
            "conflicts": self.conflicts,
        }


@dataclass
class UtteranceAnnotation:
    """Complete tonal annotation for a sentence or transcription."""

    lang: str
    text: str
    normalized_text: str
    words: list[WordAnnotation]
    tts_qa: TTSQualityReport
    entry_id: str | None = None

    @property
    def tones(self) -> list[str | None]:
        return [s.tone for w in self.words for s in w.syllables]

    @property
    def global_profile(self) -> str:
        return " ".join(w.profile for w in self.words if w.profile)

    def to_dict(self) -> dict[str, Any]:
        data: dict[str, Any] = {}
        if self.entry_id is not None:
            data["id"] = self.entry_id
        data["lang"] = self.lang
        data["text"] = self.text
        data["normalized_text"] = self.normalized_text
        data["global_profile"] = self.global_profile
        data["tones"] = self.tones
        data["tts_qa"] = self.tts_qa.to_dict()
        data["words"] = [w.to_dict() for w in self.words]
        return data
