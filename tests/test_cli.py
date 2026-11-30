"""Unit tests for the command-line interface (CLI)."""

from __future__ import annotations

import io
import json
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from tonelayer.cli import main


class TestCLI(unittest.TestCase):
    def test_list_langs(self) -> None:
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = main(["--list-langs"])
        self.assertEqual(rc, 0)
        data = json.loads(buf.getvalue())
        self.assertTrue(any(item["lang_code"] == "fon" for item in data))

    def test_tones_only_single_sentence(self) -> None:
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = main(["--lang", "fon", "--tones-only", "Mɛjitɔ́ azɔ̌mɛví lɛ́ tɔn kplé ɖo síbígbe"])
        self.assertEqual(rc, 0)
        self.assertEqual(buf.getvalue().strip(), "L-L-H L-LH-L-H H L H L H-H-L")

    def test_direct_text_and_report(self) -> None:
        out_buf = io.StringIO()
        err_buf = io.StringIO()
        with redirect_stdout(out_buf), redirect_stderr(err_buf):
            rc = main(["--lang", "fon", "--report", "axɔ́sú ɔ́ wá"])
        self.assertEqual(rc, 0)
        payload = json.loads(out_buf.getvalue())
        self.assertEqual(payload["global_profile"], "L-H-H H H")
        self.assertIn("TTS QA Report", err_buf.getvalue())

    def test_tsv_input_jsonl_output_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tsv = Path(tmp) / "in.tsv"
            tsv.write_text("id\ttext\n1\taxɔ́sú ɔ́ wá\n2\tmǐ nɔ́ ɖu nǔ\n", encoding="utf-8")
            out_path = Path(tmp) / "out.jsonl"

            rc = main(["--lang", "fon", "-i", str(tsv), "--jsonl", "-o", str(out_path)])
            self.assertEqual(rc, 0)
            lines = out_path.read_text(encoding="utf-8").strip().splitlines()
            self.assertEqual(len(lines), 2)
            row1 = json.loads(lines[0])
            row2 = json.loads(lines[1])
            self.assertEqual(row1["id"], "1")
            self.assertEqual(row2["global_profile"], "LH H L LH")


if __name__ == "__main__":
    unittest.main()
