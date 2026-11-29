"""Unit tests for the Fongbe adapter (syllabification, lexicon, context rules)."""

from __future__ import annotations

import unittest

from tonelayer import ToneAnnotator
from tonelayer.adapters.fon import FonAdapter
from tonelayer.adapters.fon.context_rules import AMBIGUOUS_FORMS
from tonelayer.adapters.fon.lexicon import build_default_lexicon


class TestFonAdapter(unittest.TestCase):
    def setUp(self) -> None:
        self.adapter = FonAdapter()
        self.annotator = ToneAnnotator(lang="fon")

    def test_lexicon_has_no_overlap_with_ambiguous_forms(self) -> None:
        lexicon = build_default_lexicon()
        overlaps = set(lexicon).intersection(AMBIGUOUS_FORMS)
        self.assertEqual(overlaps, set())

    def test_syllabification_edge_cases(self) -> None:
        cases = {
            "axɔ́sú": [("a", None), ("xɔ́", "H"), ("sú", "H")],
            "nǔnywɛ́": [("nǔ", "LH"), ("nywɛ́", "H")],
            "tɛ́nnɛ": [("tɛ́n", "H"), ("nɛ", None)],
            "hɛ̌nnu": [("hɛ̌n", "LH"), ("nu", None)],
            "donu": [("do", None), ("nu", None)],
            "dotóo": [("do", None), ("tó", "H"), ("o", None)],
            "alǔunsun": [("a", None), ("lǔ", "LH"), ("un", None), ("sun", None)],
            "atɔ́ɔ́n": [("a", None), ("tɔ́", "H"), ("ɔ́n", "H")],
            "ɖ'ayǐ": [("ɖ'a", None), ("yǐ", "LH")],
            "n'i": [("n'i", None)],
            "wǐnnyáwínnyá": [("wǐn", "LH"), ("nyá", "H"), ("wín", "H"), ("nyá", "H")],
            "nǔkún-yiya": [("nǔ", "LH"), ("kún", "H"), ("yi", None), ("ya", None)],
            "bɛ ́": [("bɛ́", "H")],
        }
        for word, expected in cases.items():
            syls = self.adapter.syllabify(word)
            got = [(s.syllable, s.graphic_tone) for s in syls]
            self.assertEqual(got, expected, f"Syllabification failed for {word}")

    def test_depressor_consonants_flagged(self) -> None:
        syls = self.adapter.syllabify("azɔ̌mɛví")
        # a (F), zɔ̌ (T), mɛ (F), ví (T)
        self.assertEqual([s.depressor for s in syls], [False, True, False, True])

    def test_capital_eth_and_greek_epsilon_normalized(self) -> None:
        self.assertEqual(self.adapter.normalize_key("Ðo"), "ɖo")
        self.assertEqual(self.adapter.normalize_key("jε"), "jɛ")
        res = self.annotator.annotate("Ðo jǐ hwenu ɔ́")
        self.assertEqual(res.words[0].profile, "L")
        self.assertEqual(res.words[1].profile, "LH")

    def test_productive_ordinals_resolved(self) -> None:
        res = self.annotator.annotate("azǎn ko nukún wegɔ́")
        self.assertEqual(res.words[-1].profile, "L-H")
        self.assertEqual(res.words[-1].status, "lexicon")

    def test_unaccented_sentence_restored_via_lexicon_and_context(self) -> None:
        res = self.annotator.annotate("Mɛjitɔ azɔmɛvi lɛ tɔn kplé ɖo sibigbe")
        self.assertEqual(res.normalized_text, "Mɛjitɔ́ azɔ̌mɛví lɛ́ tɔn kplé ɖo síbígbe")
        self.assertEqual(res.global_profile, "L-L-H L-LH-L-H H L H L H-H-L")
        self.assertTrue(res.tts_qa.tts_ready)
        self.assertEqual(res.tts_qa.accents_restored_count, 6)

    def test_context_rules_minimal_pairs(self) -> None:
        # yi (go) vs yí (take/accept)
        r_yi = self.annotator.annotate("un yi dotoxwe")
        self.assertEqual(r_yi.words[1].profile, "L")
        r_yih = self.annotator.annotate("dotoo ma yi gbe a")
        self.assertEqual(r_yih.words[2].profile, "H")

        # tɔn (possessive after plural) vs tɔ́n (go out)
        r_poss = self.annotator.annotate("vi lɛ tɔn")
        self.assertEqual(r_poss.words[2].profile, "L")
        r_verb = self.annotator.annotate("e na tɔn")
        self.assertEqual(r_verb.words[2].profile, "H")

        # ɖo ... ɖó wɛ (progressive auxiliary + main verb 'have')
        r_prog = self.annotator.annotate("vi ce ɖo zozo ɖo wɛ")
        self.assertEqual(r_prog.words[2].profile, "L")
        self.assertEqual(r_prog.words[4].profile, "H")

        # xwédo (household) vs xwedó (follow)
        r_foyer = self.annotator.annotate("xwedo ɔ bi")
        self.assertEqual(r_foyer.words[0].profile, "H-L")
        r_suivre = self.annotator.annotate("e na xwedo ali ɔ")
        self.assertEqual(r_suivre.words[2].profile, "L-H")


if __name__ == "__main__":
    unittest.main()
