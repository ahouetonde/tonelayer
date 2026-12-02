"""Command line: tonelayer "text" prints the tones."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from tonelayer.adapters.registry import get_adapter, list_adapters
from tonelayer.core.pipeline import ToneAnnotator
from tonelayer.io_utils import parse_input_file, serialize_output


def build_arg_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="tonelayer",
        description="Text in, tones out: applies the tone rules of a language to a text.",
    )
    p.add_argument("text", nargs="?", help="Text to read (otherwise -i or standard input).")
    p.add_argument("-l", "--lang", default="fon", help="Language code or alias (default: fon).")
    p.add_argument("-i", "--input", type=Path, help="Input file, .txt or .tsv.")
    p.add_argument("--col", help="Name or 0-based index of the text column of a .tsv file.")
    p.add_argument("-o", "--output", type=Path, help="Output file (default: standard output).")
    p.add_argument("--surface", action="store_true",
                   help="Apply the realization rules: pronounced tones instead of written tones.")
    p.add_argument("--variety", help="Regional variety for the realization rules (implies --surface).")
    p.add_argument("--json", action="store_true",
                   help="Detailed output: syllables, tones and the rule applied to each.")
    p.add_argument("--jsonl", action="store_true", help="Detailed output, one JSON object per line.")
    p.add_argument("--compact", action="store_true", help="With --json: single-line JSON.")
    p.add_argument("--rules", action="store_true", help="Print the rules of the language and exit.")
    p.add_argument("--list-langs", action="store_true", help="List the available languages and exit.")
    p.add_argument("--tones-only", action="store_true", help=argparse.SUPPRESS)  # former default
    return p


def main(argv: list[str] | None = None) -> int:
    parser = build_arg_parser()
    args = parser.parse_args(argv)

    if args.list_langs:
        print(json.dumps(list_adapters(), ensure_ascii=False, indent=2))
        return 0
    if args.rules:
        for r in get_adapter(args.lang).rules:
            flag = " (experimental)" if r.experimental else ""
            print(f"{r.id}  [{r.kind}{flag}]  {r.statement}\n        Reference: {r.reference}")
        return 0

    try:
        annotator = ToneAnnotator(args.lang, surface=args.surface, variety=args.variety)
    except ValueError as exc:
        parser.error(str(exc))

    single = False
    if args.input is not None:
        results = [annotator.annotate(t, entry_id=i) for i, t in parse_input_file(args.input, col=args.col)]
    elif args.text is not None:
        single, results = True, [annotator.annotate(args.text)]
    elif not sys.stdin.isatty():
        lines = [l for l in sys.stdin.read().splitlines() if l.strip()]
        if not lines:
            parser.error("Standard input is empty.")
        single = len(lines) == 1
        results = [annotator.annotate(l, entry_id=None if single else str(i)) for i, l in enumerate(lines, 1)]
    else:
        parser.error("Give a text as argument, a file with -i, or text on standard input.")

    if args.json or args.jsonl:
        data = results[0].to_dict() if single else [r.to_dict() for r in results]
        out = serialize_output(data, jsonl=args.jsonl, compact=args.compact)
    elif single:
        out = results[0].profile
    else:
        out = "\n".join(f"{r.entry_id}\t{r.profile}" for r in results)

    if args.output is not None:
        args.output.write_text(out + "\n", encoding="utf-8")
    else:
        print(out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
