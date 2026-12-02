"""Adding a language: a minimal Yoruba adapter, rules only.

    PYTHONPATH=src python3 examples/custom_adapter_example.py
"""

from __future__ import annotations

from tonelayer import GraphicSyllable, LanguageAdapter, Rule, ToneAnnotator, register_adapter
from tonelayer.core.unicode_tones import classify_combining_marks, iter_graphemes

DOT_BELOW = "̣"


@register_adapter
class MinimalYorubaAdapter(LanguageAdapter):
    lang_code = "yor"
    lang_name = "Yorùbá (minimal example)"
    aliases = ("yoruba",)
    tone_names = {"H": "high", "M": "mid", "L": "low"}
    mark_rules = {"H": "YOR-T1", "L": "YOR-T2"}
    unmarked_tone = "M"
    unmarked_rule = "YOR-T3"
    rules = (
        Rule("YOR-S1", "syllable", "One syllable per vowel; ń and ǹ are syllables of their own.",
             "Bamgbose (1966), A Grammar of Yoruba"),
        Rule("YOR-T1", "tone", "An acute accent writes a high tone.", "Standard Yoruba orthography"),
        Rule("YOR-T2", "tone", "A grave accent writes a low tone.", "Standard Yoruba orthography"),
        Rule("YOR-T3", "tone", "A vowel without accent carries a mid tone.", "Standard Yoruba orthography"),
    )

    def syllabify(self, word: str) -> list[GraphicSyllable]:
        graphemes = iter_graphemes(word)
        units = [
            i for i, (_, base, marks) in enumerate(graphemes)
            if base in "aeiou" or (base in "mn" and any(m != DOT_BELOW for m in marks))
        ]
        out, start = [], 0
        for pos, i in enumerate(units):
            end = len(graphemes) if pos == len(units) - 1 else i + 1
            nfc, _, marks = graphemes[i]
            tone, explicit = classify_combining_marks(marks, self.combining_tone_map)
            out.append(GraphicSyllable("".join(g[0] for g in graphemes[start:end]), nfc, tone, explicit))
            start = end
        return out


if __name__ == "__main__":
    print(ToneAnnotator("yor").tones("Mo ń lọ sí ọjà"))  # M H M H M-L
