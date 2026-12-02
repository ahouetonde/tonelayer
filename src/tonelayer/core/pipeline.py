"""Text in, tones out. Between the two: the rules of the language adapter."""

from __future__ import annotations

from tonelayer.adapters.base import LanguageAdapter
from tonelayer.adapters.registry import get_adapter
from tonelayer.models import SyllableAnnotation, UtteranceAnnotation, WordAnnotation


class ToneAnnotator:
    """Apply the rules of a language to a text and return the tone of each syllable.

    By default the result is the written tone: what the orthography says. With
    `surface=True` the adapter's realization rules are applied on top of it.
    """

    def __init__(
        self,
        lang: str | LanguageAdapter = "fon",
        *,
        surface: bool = False,
        variety: str | None = None,
    ) -> None:
        self.adapter = lang if isinstance(lang, LanguageAdapter) else get_adapter(lang)
        if variety is not None and variety not in self.adapter.varieties:
            raise ValueError(
                f"Unknown variety '{variety}' for {self.adapter.lang_code}: "
                f"{', '.join(self.adapter.varieties) or 'none defined'}"
            )
        self.surface = surface or variety is not None
        self.variety = variety

    def annotate(self, text: str, *, entry_id: str | None = None) -> UtteranceAnnotation:
        ad = self.adapter
        cleaned = ad.clean_text(text).strip()
        words: list[WordAnnotation] = []
        for token in ad.tokenize(cleaned):
            syllables = []
            for syl in ad.syllabify(token):
                if syl.graphic_tone is not None:
                    tone, rule = syl.graphic_tone, ad.mark_rules.get(syl.graphic_tone, "")
                elif ad.unmarked_tone is not None:
                    tone, rule = ad.unmarked_tone, ad.unmarked_rule
                else:
                    tone, rule = "?", ""
                syllables.append(
                    SyllableAnnotation(
                        syllable=syl.syllable,
                        vowel=syl.vowel,
                        depressor=syl.depressor,
                        written=syl.graphic_tone,
                        tone=tone,
                        rules=[rule] if rule else [],
                    )
                )
            words.append(WordAnnotation(word=token, syllables=syllables))
        if self.surface:
            ad.apply_surface_rules([w.syllables for w in words], variety=self.variety)
        return UtteranceAnnotation(
            lang=ad.lang_code,
            text=cleaned,
            words=words,
            level="surface" if self.surface else "written",
            entry_id=entry_id,
        )

    def tones(self, text: str) -> str:
        """Shortcut: the tone string of a text."""
        return self.annotate(text).profile
