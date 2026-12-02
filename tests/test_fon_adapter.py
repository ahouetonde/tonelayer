"""Fongbe: syllable rules, orthographic tone rules, realization rules."""

from __future__ import annotations

import unittest

from tonelayer import ToneAnnotator, get_adapter, tones


class TestFonSyllables(unittest.TestCase):
    def cut(self, word: str) -> list[str]:
        return [s.syllable for s in get_adapter("fon").syllabify(word)]

    def test_one_vowel_per_syllable(self) -> None:
        self.assertEqual(self.cut("mɛjitɔ́"), ["mɛ", "ji", "tɔ́"])
        self.assertEqual(self.cut("lɛ́ɛ"), ["lɛ́", "ɛ"])
        self.assertEqual(self.cut("atɔ́ɔ́n"), ["a", "tɔ́", "ɔ́n"])

    def test_nasal_vowels(self) -> None:
        self.assertEqual(self.cut("tɔn"), ["tɔn"])
        self.assertEqual(self.cut("kanɖé"), ["kan", "ɖé"])
        self.assertEqual(self.cut("ɛnɛ"), ["ɛ", "nɛ"])
        self.assertEqual(self.cut("anyi"), ["a", "nyi"])

    def test_digraphs_stay_in_the_onset(self) -> None:
        self.assertEqual(self.cut("síbígbe"), ["sí", "bí", "gbe"])
        self.assertEqual(self.cut("kplé"), ["kplé"])
        self.assertEqual(self.cut("xwé"), ["xwé"])

    def test_hyphen_and_elision(self) -> None:
        self.assertEqual(self.cut("ɖ'é"), ["ɖ'é"])
        self.assertEqual(len(self.cut("kpɛ́ɖé-kpɛ́ɖé")), 4)


class TestFonWrittenTones(unittest.TestCase):
    def test_reference_sentence(self) -> None:
        self.assertEqual(
            tones("Mɛjitɔ́ azɔ̌mɛví lɛ́ tɔn kplé ɖo síbígbe"),
            "L-L-H L-LH-L-H H L H L H-H-L",
        )

    def test_each_accent(self) -> None:
        self.assertEqual(tones("á à ǎ â ā a"), "H L LH HL M L")
        self.assertEqual(tones("ɔ́ ɔ̀ ɔ̌ ɛ́ ɛ̌"), "H L LH H LH")

    def test_breve_is_read_as_caron(self) -> None:
        self.assertEqual(tones("ă"), "LH")

    def test_no_dictionary(self) -> None:
        # The tool reads the text as written: no accent, low tone, whatever the word.
        self.assertEqual(tones("Mɛjitɔ azɔmɛvi"), "L-L-L L-L-L-L")
        self.assertEqual(tones("zzzgbudu"), "L-L")

    def test_stray_space_before_accent(self) -> None:
        self.assertEqual(tones("bɛ ́"), "H")

    def test_rules_are_reported(self) -> None:
        syls = ToneAnnotator("fon").annotate("azɔ̌ ɖé").words
        self.assertEqual(syls[0].syllables[0].rules, ["FON-T6"])
        self.assertEqual(syls[0].syllables[1].rules, ["FON-T3"])
        self.assertEqual(syls[1].syllables[0].rules, ["FON-T1"])
        self.assertTrue(syls[1].syllables[0].depressor)


class TestFonSurfaceRules(unittest.TestCase):
    def surface(self, text: str, variety: str | None = None) -> str:
        return tones(text, surface=True, variety=variety)

    def test_low_between_two_highs(self) -> None:
        # Compound of the standard example: /xwèví-sà-tɔ́/ is pronounced [xwèvísá!tɔ́]
        self.assertEqual(tones("xwèvísàtɔ́"), "L-H-L-H")
        self.assertEqual(self.surface("xwèvísàtɔ́"), "L-H-H-!H")

    def test_rising_after_high(self) -> None:
        self.assertEqual(self.surface("ábǎ"), "H-H")

    def test_rising_before_high(self) -> None:
        self.assertEqual(self.surface("nǔɖé"), "L-H")

    def test_rules_stop_at_word_limits(self) -> None:
        self.assertEqual(self.surface("á bǎ"), "H LH")

    def test_ouidah(self) -> None:
        self.assertEqual(self.surface("mǐ wê", "ouidah"), "M M")

    def test_unknown_variety(self) -> None:
        with self.assertRaises(ValueError):
            ToneAnnotator("fon", variety="nowhere")

    def test_every_rule_has_a_reference(self) -> None:
        rules = get_adapter("fon").rules
        self.assertEqual(len({r.id for r in rules}), len(rules))
        self.assertTrue(all(r.statement and r.reference for r in rules))
        self.assertTrue(all(r.experimental for r in rules if r.kind == "surface"))


if __name__ == "__main__":
    unittest.main()
