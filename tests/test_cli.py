"""Command line: one text in, one tone string out."""

from __future__ import annotations

import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from tonelayer.cli import main


def run(*argv: str) -> str:
    buf = io.StringIO()
    with redirect_stdout(buf):
        code = main(list(argv))
    assert code == 0
    return buf.getvalue().strip()


class TestCli(unittest.TestCase):
    def test_text_in_tones_out(self) -> None:
        self.assertEqual(run("Mɛjitɔ́ azɔ̌mɛví lɛ́ tɔn"), "L-L-H L-LH-L-H H L")

    def test_surface(self) -> None:
        self.assertEqual(run("--surface", "xwèvísàtɔ́"), "L-H-H-!H")

    def test_json(self) -> None:
        data = json.loads(run("--json", "azɔ̌"))
        self.assertEqual(data["tones"], "L-LH")
        self.assertEqual(data["words"][0]["syllables"][1]["rules"], ["FON-T3"])

    def test_file(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "in.tsv"
            path.write_text("id\ttext\na1\tɖé wǎ\na2\tkplé\n", encoding="utf-8")
            self.assertEqual(run("-i", str(path)), "a1\tH LH\na2\tH")

    def test_rules_and_languages(self) -> None:
        self.assertIn("FON-T6", run("--rules"))
        self.assertEqual(json.loads(run("--list-langs"))[0]["lang_code"], "fon")


if __name__ == "__main__":
    unittest.main()
