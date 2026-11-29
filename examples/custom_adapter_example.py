"""Minimal example: plugging a new tonal language into tonelayer (Yoruba `yor`).

Run with:
    PYTHONPATH=src python3 examples/custom_adapter_example.py
"""

from __future__ import annotations

import json

from tonelayer import GraphicSyllable, LanguageAdapter, ToneAnnotator, register_adapter
from tonelayer.core.unicode_tones import classify_combining_marks, iter_graphemes

YORUBA_VOWELS = frozenset({"a", "e", "i", "o", "u"})
YORUBA_SYLLABIC_NASALS = frozenset({"m", "n"})
COMBINING_DOT_BELOW = "\u0323"


@register_adapter
class MinimalYorubaAdapter(LanguageAdapter):
    """Minimal Yoruba adapter example (3 lexical tones: H acute, L grave, M unmarked)."""

    lang_code = "yor"
    lang_name = "Yorùbá (minimal example)"
    aliases = ("yoruba", "yorùbá")

    tone_names = {"H": "high", "M": "mid", "L": "low"}
    # In standard Yoruba orthography, an unmarked vowel represents Mid (M)
    unmarked_candidates = ("M",)
    default_unmarked_tone = "M"
    canonical_unmarked_tone = "M"

    def syllabify(self, word: str) -> list[GraphicSyllable]:
        graphemes = iter_graphemes(word)
        tbu_indices: list[int] = []

        for idx, (_, base, marks) in enumerate(graphemes):
            if base in YORUBA_VOWELS:
                tbu_indices.append(idx)
            elif base in YORUBA_SYLLABIC_NASALS and any(m != COMBINING_DOT_BELOW for m in marks):
                # Tone-bearing syllabic nasals (ń, ǹ, ḿ, m̀)
                tbu_indices.append(idx)

        syllables: list[GraphicSyllable] = []
        start = 0
        for pos, tbu_idx in enumerate(tbu_indices):
            end = len(graphemes) if pos == len(tbu_indices) - 1 else tbu_idx + 1
            syl_text = "".join(g[0] for g in graphemes[start:end])
            v_nfc, _, v_marks = graphemes[tbu_idx]
            graphic_tone, explicit = classify_combining_marks(v_marks, self.combining_tone_map)
            syllables.append(
                GraphicSyllable(
                    syllable=syl_text,
                    vowel=v_nfc,
                    graphic_tone=graphic_tone,
                    explicit=explicit,
                )
            )
            start = end
        return syllables

    def build_default_lexicon(self) -> dict[str, str]:
        # Normalized tone-stripped keys -> canonical forms
        return {
            "mo": "mo",
            "n": "ń",
            "lo": "lọ",
            "si": "sí",
            "oja": "ọjà",
            "bawo": "báwo",
            "ni": "ni",
        }


if __name__ == "__main__":
    annotator = ToneAnnotator(lang="yor")
    result = annotator.annotate("Mo ń lọ sí ọjà")
    print(json.dumps(result.to_dict(), ensure_ascii=False, indent=2))
