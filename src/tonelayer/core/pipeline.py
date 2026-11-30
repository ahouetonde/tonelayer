"""Language-agnostic text-to-tones annotation engine.

Given a text transcription and a `LanguageAdapter`:
  1. Syllabifies each word and reads explicit Unicode diacritics.
  2. Resolves and verifies tones using the adapter's unambiguous lexicon and context rules.
  3. Marks unknown unmarked vowels as `unresolved` (`?`) instead of guessing.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from tonelayer.adapters.base import LanguageAdapter
from tonelayer.adapters.registry import get_adapter
from tonelayer.core.unicode_tones import preserve_initial_case
from tonelayer.models import (
    GraphicSyllable,
    SyllableAnnotation,
    TTSQualityReport,
    UtteranceAnnotation,
    WordAnnotation,
)


class ToneAnnotator:
    """Configurable text-to-tones annotator backed by a pluggable language adapter."""

    def __init__(
        self,
        lang: str | LanguageAdapter = "fon",
        *,
        extra_lexicon: dict[str, str] | Path | None = None,
        use_lexicon: bool = True,
        use_context: bool = True,
        prefer_text: bool = False,
        fallback_unmarked: bool = False,
    ) -> None:
        self.adapter: LanguageAdapter = (
            lang if isinstance(lang, LanguageAdapter) else get_adapter(lang)
        )
        self.use_lexicon = use_lexicon
        self.use_context = use_context
        self.prefer_text = prefer_text
        self.fallback_unmarked = fallback_unmarked

        self.lexicon: dict[str, str] = self.adapter.build_default_lexicon()
        if isinstance(extra_lexicon, Path):
            self.lexicon.update(self.adapter.load_external_lexicon(extra_lexicon))
        elif isinstance(extra_lexicon, dict):
            for k, v in extra_lexicon.items():
                self.lexicon[self.adapter.normalize_key(k)] = v

    def _tone_name(self, code: str | None) -> str | None:
        if code is None:
            return None
        return self.adapter.tone_names.get(code, code)

    def _candidate_tones_for_ambiguous(self, base: str, syl_index: int) -> list[str]:
        forms = self.adapter.ambiguous_forms(base)
        seen: list[str] = []
        for form in forms:
            tones = self.adapter.canonical_tones(form)
            if syl_index < len(tones) and tones[syl_index] not in seen:
                seen.append(tones[syl_index])
        return seen or list(self.adapter.unmarked_candidates)

    def _resolve_with_expected(
        self,
        raw_word: str,
        graphic_syls: list[GraphicSyllable],
        expected_form: str,
        source_name: str,
        *,
        rule: str | None = None,
        base_confidence: str = "high",
    ) -> tuple[list[SyllableAnnotation], str, bool]:
        expected_tones = self.adapter.canonical_tones(expected_form)
        if len(expected_tones) != len(graphic_syls):
            return (
                self._resolve_unmatched(graphic_syls, ambiguous_base=None),
                raw_word,
                False,
            )

        resolved: list[SyllableAnnotation] = []
        word_has_conflict = False

        for syl, exp_tone in zip(graphic_syls, expected_tones):
            g_tone = syl.graphic_tone
            if g_tone is None:
                resolved.append(
                    SyllableAnnotation(
                        syllable=syl.syllable,
                        vowel=syl.vowel,
                        depressor=syl.depressor,
                        graphic_tone=None,
                        explicit=False,
                        tone=exp_tone,
                        tone_name=self._tone_name(exp_tone),
                        source=source_name,
                        confidence=base_confidence,
                        accent_restored=(exp_tone != self.adapter.canonical_unmarked_tone),
                        conflict=False,
                        rule=rule,
                    )
                )
            elif g_tone == exp_tone:
                resolved.append(
                    SyllableAnnotation(
                        syllable=syl.syllable,
                        vowel=syl.vowel,
                        depressor=syl.depressor,
                        graphic_tone=g_tone,
                        explicit=True,
                        tone=exp_tone,
                        tone_name=self._tone_name(exp_tone),
                        source=f"diacritic+{source_name}",
                        confidence="high",
                        accent_restored=False,
                        conflict=False,
                        rule=rule,
                    )
                )
            else:
                word_has_conflict = True
                chosen = g_tone if self.prefer_text else exp_tone
                resolved.append(
                    SyllableAnnotation(
                        syllable=syl.syllable,
                        vowel=syl.vowel,
                        depressor=syl.depressor,
                        graphic_tone=g_tone,
                        explicit=True,
                        tone=chosen,
                        tone_name=self._tone_name(chosen),
                        source="diacritic" if self.prefer_text else source_name,
                        confidence="conflict",
                        accent_restored=False,
                        conflict=True,
                        expected_tone=exp_tone,
                        rule=rule,
                    )
                )

        norm_form = (
            raw_word
            if (self.prefer_text and word_has_conflict)
            else preserve_initial_case(raw_word, expected_form)
        )
        return resolved, norm_form, word_has_conflict

    def _resolve_unmatched(
        self,
        graphic_syls: list[GraphicSyllable],
        *,
        ambiguous_base: str | None = None,
    ) -> list[SyllableAnnotation]:
        resolved: list[SyllableAnnotation] = []
        for idx, syl in enumerate(graphic_syls):
            g_tone = syl.graphic_tone
            if g_tone is not None:
                resolved.append(
                    SyllableAnnotation(
                        syllable=syl.syllable,
                        vowel=syl.vowel,
                        depressor=syl.depressor,
                        graphic_tone=g_tone,
                        explicit=True,
                        tone=g_tone,
                        tone_name=self._tone_name(g_tone),
                        source="diacritic",
                        confidence="medium",
                    )
                )
            elif self.fallback_unmarked and ambiguous_base is None:
                fb = self.adapter.default_unmarked_tone
                resolved.append(
                    SyllableAnnotation(
                        syllable=syl.syllable,
                        vowel=syl.vowel,
                        depressor=syl.depressor,
                        graphic_tone=None,
                        explicit=False,
                        tone=fb,
                        tone_name=self._tone_name(fb),
                        source="default_unmarked",
                        confidence="low",
                    )
                )
            else:
                cands = (
                    self._candidate_tones_for_ambiguous(ambiguous_base, idx)
                    if ambiguous_base is not None
                    else list(self.adapter.unmarked_candidates)
                )
                resolved.append(
                    SyllableAnnotation(
                        syllable=syl.syllable,
                        vowel=syl.vowel,
                        depressor=syl.depressor,
                        graphic_tone=None,
                        explicit=False,
                        tone=None,
                        tone_name=None,
                        source="unresolved",
                        confidence="unknown",
                        candidates=cands,
                    )
                )
        return resolved

    def annotate(
        self,
        text: str,
        *,
        entry_id: str | None = None,
    ) -> UtteranceAnnotation:
        """Annotate a full sentence or transcription."""
        cleaned = self.adapter.clean_text(text).strip()
        raw_tokens = self.adapter.tokenize(cleaned)
        bases = [self.adapter.normalize_key(tok) for tok in raw_tokens]

        all_graphic_syls: list[GraphicSyllable] = []
        words_out: list[WordAnnotation] = []
        normalized_tokens: list[str] = []
        oov_words: list[str] = []

        for idx, (tok, base) in enumerate(zip(raw_tokens, bases)):
            graphic_syls = self.adapter.syllabify(tok)
            all_graphic_syls.extend(graphic_syls)
            status = "out_of_lexicon"
            norm_form = tok

            canonical = (
                self.adapter.lookup_lexicon(tok, self.lexicon) if self.use_lexicon else None
            )
            if canonical is not None:
                resolved_syls, norm_form, has_conflict = self._resolve_with_expected(
                    tok, graphic_syls, canonical, "lexicon", base_confidence="high"
                )
                status = "conflict" if has_conflict else "lexicon"

            elif self.use_context and self.adapter.is_ambiguous(base):
                ctx = self.adapter.resolve_context(raw_tokens, bases, idx, text=cleaned)
                if ctx is not None:
                    resolved_syls, norm_form, has_conflict = self._resolve_with_expected(
                        tok,
                        graphic_syls,
                        ctx.form,
                        "context",
                        rule=ctx.rule,
                        base_confidence=ctx.confidence,
                    )
                    status = "conflict" if has_conflict else "context"
                else:
                    resolved_syls = self._resolve_unmatched(graphic_syls, ambiguous_base=base)
                    status = "ambiguous_unresolved"

            else:
                resolved_syls = self._resolve_unmatched(graphic_syls, ambiguous_base=None)
                if any(s.tone is None for s in resolved_syls) and tok not in oov_words:
                    oov_words.append(tok)

            normalized_tokens.append(norm_form)
            words_out.append(
                WordAnnotation(
                    word=tok,
                    normalized_form=norm_form,
                    status=status,
                    syllables=resolved_syls,
                )
            )

        all_syls = [s for w in words_out for s in w.syllables]
        syl_count = len(all_syls)
        resolved_count = sum(1 for s in all_syls if s.tone is not None)
        unresolved_count = syl_count - resolved_count
        unmarked_count = sum(1 for s in all_syls if not s.explicit)
        unmarked_resolved = sum(1 for s in all_syls if (not s.explicit and s.tone is not None))
        restored_count = sum(1 for s in all_syls if s.accent_restored)

        conflicts: list[dict[str, Any]] = []
        for w in words_out:
            for s in w.syllables:
                if s.conflict:
                    item: dict[str, Any] = {
                        "word": w.word,
                        "syllable": s.syllable,
                        "graphic_tone": s.graphic_tone,
                        "selected_tone": s.tone,
                        "source": s.source,
                    }
                    if s.expected_tone is not None:
                        item["expected_tone"] = s.expected_tone
                    conflicts.append(item)

        qa = TTSQualityReport(
            syllable_count=syl_count,
            resolved_count=resolved_count,
            unresolved_count=unresolved_count,
            resolution_rate=round(resolved_count / syl_count, 4) if syl_count else 1.0,
            unmarked_vowel_count=unmarked_count,
            unmarked_resolved_count=unmarked_resolved,
            accents_restored_count=restored_count,
            conflict_count=len(conflicts),
            tts_ready=(unresolved_count == 0 and len(conflicts) == 0),
            detected_convention=self.adapter.detect_convention(all_graphic_syls),
            oov_words=oov_words,
            conflicts=conflicts,
        )

        return UtteranceAnnotation(
            entry_id=entry_id,
            lang=self.adapter.lang_code,
            text=cleaned,
            normalized_text=" ".join(normalized_tokens),
            words=words_out,
            tts_qa=qa,
        )

    def annotate_word(self, word: str) -> WordAnnotation:
        """Annotate a single isolated word."""
        utt = self.annotate(word)
        if utt.words:
            return utt.words[0]
        return WordAnnotation(word=word, normalized_form=word, status="empty", syllables=[])
