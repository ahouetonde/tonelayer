"""Unit tests for the multi-layer pipeline, TTS QA metrics, external lexicons, and F0 layer."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from tonelayer import AudioToneAnalyzer, ToneAnnotator


class TestPipelineAndQA(unittest.TestCase):
    def test_unmarked_oov_is_never_assumed_low_by_default(self) -> None:
        annotator = ToneAnnotator(lang="fon")
        res = annotator.annotate("axɔ́sú ɔ́ xɔ blablabla")
        oov = res.words[-1]

        self.assertEqual(oov.status, "out_of_lexicon")
        self.assertEqual(oov.tones, [None, None, None])
        self.assertEqual(oov.profile, "?-?-?")
        self.assertEqual(oov.syllables[0].source, "unresolved")
        self.assertEqual(oov.syllables[0].candidates, ["L", "M"])
        self.assertFalse(res.tts_qa.tts_ready)
        self.assertIn("blablabla", res.tts_qa.oov_words)

    def test_fallback_unmarked_opt_in(self) -> None:
        annotator = ToneAnnotator(lang="fon", fallback_unmarked=True)
        res = annotator.annotate("blabla")
        self.assertEqual(res.words[0].profile, "L-L")
        self.assertEqual(res.words[0].syllables[0].source, "default_unmarked")
        self.assertEqual(res.words[0].syllables[0].confidence, "low")

    def test_conflict_detection_and_prefer_text(self) -> None:
        # 'wɛ' is L in the lexicon; an erroneously accented 'wɛ́' must flag a conflict
        ann_norm = ToneAnnotator(lang="fon")
        r1 = ann_norm.annotate("bǐ wɛ́ wá")
        self.assertEqual(r1.tts_qa.conflict_count, 1)
        self.assertEqual(r1.words[1].tones, ["L"])
        self.assertFalse(r1.tts_qa.tts_ready)

        ann_text = ToneAnnotator(lang="fon", prefer_text=True)
        r2 = ann_text.annotate("bǐ wɛ́ wá")
        self.assertEqual(r2.tts_qa.conflict_count, 1)
        self.assertEqual(r2.words[1].tones, ["H"])

    def test_external_lexicon_tsv_and_json(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tsv_path = Path(tmp) / "extra.tsv"
            tsv_path.write_text("# comment\nblablá\n", encoding="utf-8")
            ann = ToneAnnotator(lang="fon", extra_lexicon=tsv_path)
            r = ann.annotate("blabla")
            self.assertEqual(r.words[0].profile, "L-H")
            self.assertTrue(r.tts_qa.tts_ready)

            json_path = Path(tmp) / "extra.json"
            json_path.write_text(json.dumps({"zuzu": "zǔzú"}), encoding="utf-8")
            ann2 = ToneAnnotator(lang="fon", extra_lexicon=json_path)
            r2 = ann2.annotate("zuzu")
            self.assertEqual(r2.words[0].profile, "LH-H")

    def test_audio_f0_layer_resolves_oov_and_flags_conflict(self) -> None:
        # Synthetic speaker median at 150 Hz:
        # Word 1 ("axɔ́sú", 0.0-0.6s): a=150Hz (M), xɔ́=180Hz (H), sú=110Hz (L -> audio conflict vs H!)
        # Word 2 ("tutu", OOV, 0.6-1.0s): tu=180Hz (H), tu=120Hz (L)
        times: list[float] = []
        f0_hz: list[float | None] = []
        t = 0.0
        while t <= 1.0:
            times.append(round(t, 4))
            if t < 0.2:
                f0_hz.append(150.0)
            elif t < 0.4:
                f0_hz.append(180.0)
            elif t < 0.6:
                f0_hz.append(110.0)
            elif t < 0.8:
                f0_hz.append(180.0)
            else:
                f0_hz.append(120.0)
            t += 0.01

        analyzer = AudioToneAnalyzer(times=times, f0_hz=f0_hz)
        alignments = [
            {"word": "axɔ́sú", "start": 0.0, "end": 0.6},
            {"word": "tutu", "start": 0.6, "end": 1.0},
        ]

        annotator = ToneAnnotator(lang="fon")
        res = annotator.annotate("axɔ́sú tutu", audio_analyzer=analyzer, alignments=alignments)

        # Syllable 'sú' (text H vs audio L) must flag audio_conflict
        self.assertTrue(res.words[0].syllables[2].audio_conflict)
        self.assertGreaterEqual(res.tts_qa.conflict_count, 1)

        # OOV word 'tutu' must be resolved by audio_f0 (H-L)
        self.assertEqual(res.words[1].tones, ["H", "L"])
        self.assertEqual(res.words[1].syllables[0].source, "audio_f0")
        self.assertEqual(res.words[1].syllables[1].source, "audio_f0")


if __name__ == "__main__":
    unittest.main()
