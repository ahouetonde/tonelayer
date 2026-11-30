"""Command-line interface (CLI) for tonelayer."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from tonelayer.adapters.registry import list_adapters
from tonelayer.core.pipeline import ToneAnnotator
from tonelayer.io_utils import format_qa_report, parse_input_file, serialize_output


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="tonelayer",
        description="Extract and normalize tones from text transcriptions (text in -> tones out).",
    )
    parser.add_argument(
        "text",
        nargs="?",
        help="Sentence or transcription to annotate (otherwise use -i or stdin).",
    )
    parser.add_argument(
        "-l",
        "--lang",
        default="fon",
        help="Language code or adapter alias to use (default: fon).",
    )
    parser.add_argument(
        "--list-langs",
        action="store_true",
        help="List all registered language adapters as JSON and exit.",
    )
    parser.add_argument(
        "-i",
        "--input",
        type=Path,
        help="Input plain text (.txt) or tab-separated (.tsv) file.",
    )
    parser.add_argument(
        "--col",
        help="Column name or 0-based index to read from a TSV input file.",
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        help="Output file path (defaults to stdout).",
    )
    parser.add_argument(
        "--tones-only",
        action="store_true",
        help="Output plain text tone profiles only (e.g. L-L-H L-LH-L-H) instead of JSON.",
    )
    parser.add_argument(
        "--jsonl",
        action="store_true",
        help="Emit JSON Lines (one JSON object per line).",
    )
    parser.add_argument(
        "--lexicon",
        type=Path,
        help="Additional custom tonal lexicon file (.json or .tsv/.txt).",
    )
    parser.add_argument(
        "--no-lexicon",
        action="store_true",
        help="Disable the built-in unambiguous lexicon.",
    )
    parser.add_argument(
        "--no-context",
        action="store_true",
        help="Disable contextual disambiguation rules.",
    )
    parser.add_argument(
        "--prefer-text",
        action="store_true",
        help="When text diacritics conflict with lexicon/context, keep the text diacritic.",
    )
    parser.add_argument(
        "--fallback-unmarked",
        action="store_true",
        help="Assign the adapter default tone to unmarked OOV vowels (not recommended for TTS QA).",
    )
    parser.add_argument(
        "--report",
        action="store_true",
        help="Print a summary QA report to stderr.",
    )
    parser.add_argument(
        "--compact",
        action="store_true",
        help="Emit compact single-line JSON.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_arg_parser()
    args = parser.parse_args(argv)

    if args.list_langs:
        print(json.dumps(list_adapters(), ensure_ascii=False, indent=2))
        return 0

    annotator = ToneAnnotator(
        lang=args.lang,
        extra_lexicon=args.lexicon,
        use_lexicon=not args.no_lexicon,
        use_context=not args.no_context,
        prefer_text=args.prefer_text,
        fallback_unmarked=args.fallback_unmarked,
    )

    single_mode = False
    if args.input is not None:
        entries = parse_input_file(args.input, col=args.col)
        results = [annotator.annotate(text, entry_id=entry_id) for entry_id, text in entries]
    elif args.text is not None:
        single_mode = True
        results = [annotator.annotate(args.text)]
    elif not sys.stdin.isatty():
        stdin_text = sys.stdin.read().strip()
        if not stdin_text:
            parser.error("Standard input is empty.")
        lines = [line for line in stdin_text.splitlines() if line.strip()]
        if len(lines) == 1:
            single_mode = True
            results = [annotator.annotate(lines[0])]
        else:
            results = [annotator.annotate(line, entry_id=str(idx)) for idx, line in enumerate(lines, start=1)]
    else:
        parser.error("Provide input text as an argument, a file with -i, or via stdin.")

    if args.report:
        print(format_qa_report(results, annotator.adapter), file=sys.stderr)

    if args.tones_only:
        if single_mode:
            serialized = results[0].global_profile
        else:
            serialized = "\n".join(
                f"{r.entry_id}\t{r.global_profile}" if r.entry_id is not None else r.global_profile
                for r in results
            )
    else:
        output_data: Any = results[0].to_dict() if single_mode else [r.to_dict() for r in results]
        serialized = serialize_output(output_data, jsonl=args.jsonl, compact=args.compact)

    if args.output is not None:
        args.output.write_text(serialized + "\n", encoding="utf-8")
    else:
        print(serialized)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
