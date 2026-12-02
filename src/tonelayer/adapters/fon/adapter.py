"""Fongbe language adapter (ISO 639-3: fon, DGLN / CENALA orthography)."""

from __future__ import annotations

from tonelayer.adapters.base import LanguageAdapter
from tonelayer.adapters.fon import rules as fon_rules
from tonelayer.core.unicode_tones import classify_combining_marks, iter_graphemes
from tonelayer.models import GraphicSyllable, SyllableAnnotation

BASE_VOWELS = frozenset({"a", "e", "ɛ", "i", "o", "ɔ", "u"})
NASALIZABLE_VOWELS = frozenset({"a", "ɛ", "i", "ɔ", "u"})
DEPRESSOR_INITIALS = frozenset({"b", "d", "ɖ", "g", "j", "v", "z", "h"})
FON_CHAR_MAP = {"ε": "ɛ", "ð": "ɖ"}


def _is_nasal_onset(onset_bases: list[str]) -> bool:
    letters = [c for c in onset_bases if c not in ("'", "’")]
    return bool(letters) and letters[0] in ("m", "n")


def _is_depressor_onset(onset_bases: list[str]) -> bool:
    letters = [c for c in onset_bases if c not in ("'", "’")]
    return bool(letters) and letters[0] in DEPRESSOR_INITIALS


class FonAdapter(LanguageAdapter):
    """Fongbe: syllable rules FON-S, orthographic tone rules FON-T, realization rules FON-P."""

    lang_code = "fon"
    lang_name = "Fongbe (Fon)"
    aliases = ("fongbe", "fongbè", "fɔngbe", "fɔngbè")

    tone_names = {
        "H": "high",
        "L": "low",
        "LH": "rising",
        "HL": "falling",
        "M": "mid",
        "!H": "downstepped high",
    }
    mark_rules = {"H": "FON-T1", "L": "FON-T2", "LH": "FON-T3", "HL": "FON-T4", "M": "FON-T5"}
    unmarked_tone = "L"
    unmarked_rule = "FON-T6"
    varieties = fon_rules.VARIETIES
    rules = fon_rules.RULES

    def _syllabify_component(self, component: str) -> list[GraphicSyllable]:
        graphemes = iter_graphemes(component, char_map=FON_CHAR_MAP)
        vowel_positions = [idx for idx, (_, base, _) in enumerate(graphemes) if base in BASE_VOWELS]
        if not vowel_positions:
            return []

        syllables: list[GraphicSyllable] = []
        start = 0

        for pos_idx, v_idx in enumerate(vowel_positions):
            onset_graphemes = graphemes[start:v_idx]
            onset_bases = [g[1] for g in onset_graphemes]
            v_nfc, v_base, v_marks = graphemes[v_idx]
            coda_end = v_idx + 1

            is_last_vowel = pos_idx == len(vowel_positions) - 1
            if is_last_vowel:
                coda_end = len(graphemes)
            else:
                next_v_idx = vowel_positions[pos_idx + 1]
                # Only a, ɛ, i, ɔ, u nasalize in native Fongbe; no written -n coda after m/n/ny
                if (
                    v_idx + 1 < next_v_idx
                    and graphemes[v_idx + 1][1] == "n"
                    and v_base in NASALIZABLE_VOWELS
                    and not _is_nasal_onset(onset_bases)
                ):
                    consonants_between = next_v_idx - (v_idx + 1)
                    after_n = graphemes[v_idx + 2][1] if v_idx + 2 < len(graphemes) else ""
                    if consonants_between >= 2 and after_n != "y":
                        coda_end = v_idx + 2

            syl_text = "".join(g[0] for g in graphemes[start:coda_end])
            graphic_tone, explicit = classify_combining_marks(
                v_marks, combining_map=self.combining_tone_map
            )
            syllables.append(
                GraphicSyllable(
                    syllable=syl_text,
                    vowel=v_nfc,
                    graphic_tone=graphic_tone,
                    explicit=explicit,
                    depressor=_is_depressor_onset(onset_bases),
                )
            )
            start = coda_end

        return syllables

    def syllabify(self, word: str) -> list[GraphicSyllable]:
        syllables: list[GraphicSyllable] = []
        for part in self.clean_text(word).split("-"):
            if part:
                syllables.extend(self._syllabify_component(part))
        return syllables

    def apply_surface_rules(
        self,
        words: list[list[SyllableAnnotation]],
        *,
        variety: str | None = None,
    ) -> None:
        fon_rules.apply_surface_rules(words, variety=variety)
