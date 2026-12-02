"""Registry and a second, synthetic language."""

from __future__ import annotations

import unittest

from tonelayer import (
    GraphicSyllable,
    LanguageAdapter,
    ToneAnnotator,
    get_adapter,
    list_adapters,
    register_adapter,
)
from tonelayer.core.unicode_tones import classify_combining_marks, iter_graphemes


class OneVowelPerSyllable(LanguageAdapter):
    lang_code = "tst"
    lang_name = "TestLang"
    aliases = ("testlang",)

    def syllabify(self, word: str) -> list[GraphicSyllable]:
        out = []
        for nfc, base, marks in iter_graphemes(word):
            if base in "aeiou":
                tone, explicit = classify_combining_marks(marks)
                out.append(GraphicSyllable(nfc, nfc, tone, explicit))
        return out


class MidWhenUnmarked(OneVowelPerSyllable):
    lang_code = "tsm"
    aliases = ()
    unmarked_tone = "M"
    unmarked_rule = "TSM-1"


class TestRegistry(unittest.TestCase):
    def test_fon_and_aliases(self) -> None:
        self.assertEqual(get_adapter("fon").lang_code, "fon")
        self.assertEqual(get_adapter("fongbe").lang_code, "fon")
        self.assertIn("fon", [a["lang_code"] for a in list_adapters()])

    def test_unknown_language(self) -> None:
        with self.assertRaises(KeyError):
            get_adapter("unknown_language_xyz")

    def test_invalid_adapter(self) -> None:
        with self.assertRaises(TypeError):
            register_adapter(object)  # type: ignore[arg-type]

    def test_unmarked_vowel_without_rule_is_not_guessed(self) -> None:
        register_adapter(OneVowelPerSyllable)
        self.assertEqual(ToneAnnotator("testlang").tones("bàbá kilo"), "L-H ?-?")

    def test_unmarked_vowel_with_rule(self) -> None:
        register_adapter(MidWhenUnmarked)
        res = ToneAnnotator("tsm").annotate("bàbá kilo")
        self.assertEqual(res.profile, "L-H M-M")
        self.assertEqual(res.words[1].syllables[0].rules, ["TSM-1"])


if __name__ == "__main__":
    unittest.main()
