"""Unit tests for the adapter registry and multi-language extensibility."""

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


class DummyThreeToneAdapter(LanguageAdapter):
    """Minimal synthetic 3-tone test adapter (H / M / L)."""

    lang_code = "tst"
    lang_name = "TestLang"
    aliases = ("testlang",)
    tone_names = {"H": "high", "M": "mid", "L": "low"}
    unmarked_candidates = ("M",)
    default_unmarked_tone = "M"
    canonical_unmarked_tone = "M"

    def syllabify(self, word: str) -> list[GraphicSyllable]:
        graphemes = iter_graphemes(word)
        v_pos = [i for i, (_, b, _) in enumerate(graphemes) if b in set("aeiou")]
        syls: list[GraphicSyllable] = []
        start = 0
        for p, v_idx in enumerate(v_pos):
            end = len(graphemes) if p == len(v_pos) - 1 else v_idx + 1
            text = "".join(g[0] for g in graphemes[start:end])
            v_nfc, _, marks = graphemes[v_idx]
            graphic_tone, explicit = classify_combining_marks(marks)
            syls.append(
                GraphicSyllable(
                    syllable=text,
                    vowel=v_nfc,
                    graphic_tone=graphic_tone,
                    explicit=explicit,
                )
            )
            start = end
        return syls

    def build_default_lexicon(self) -> dict[str, str]:
        return {"baba": "bàbá", "kilo": "kilo"}


class TestRegistryAndAdapters(unittest.TestCase):
    def test_builtin_fon_adapter_registered_with_aliases(self) -> None:
        a1 = get_adapter("fon")
        a2 = get_adapter("fongbe")
        self.assertEqual(a1.lang_code, "fon")
        self.assertEqual(a2.lang_code, "fon")

        codes = [item["lang_code"] for item in list_adapters()]
        self.assertIn("fon", codes)

    def test_unknown_language_raises_key_error(self) -> None:
        with self.assertRaises(KeyError):
            get_adapter("unknown_language_xyz")

    def test_register_and_use_custom_adapter(self) -> None:
        register_adapter(DummyThreeToneAdapter)
        annotator = ToneAnnotator(lang="testlang")
        res = annotator.annotate("baba kilo zuzu")

        self.assertEqual(res.lang, "tst")
        # baba -> bàbá (L-H via lexicon), kilo -> M-M (via lexicon), zuzu -> unresolved OOV (["M"])
        self.assertEqual(res.words[0].profile, "L-H")
        self.assertEqual(res.words[1].profile, "M-M")
        self.assertEqual(res.words[2].profile, "?-?")
        self.assertEqual(res.words[2].syllables[0].candidates, ["M"])
        self.assertEqual(res.tts_qa.oov_words, ["zuzu"])
        self.assertFalse(res.tts_qa.tts_ready)

    def test_register_invalid_type_raises(self) -> None:
        with self.assertRaises(TypeError):
            register_adapter(object)  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
