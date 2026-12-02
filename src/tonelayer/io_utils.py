"""Input and output helpers: .txt and .tsv files in, JSON or JSON Lines out."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

TEXT_COLUMNS = ("text", "transcription", "sentence", "fon")
ID_COLUMNS = ("id", "no", "num")


def parse_input_file(path: Path, *, col: str | None = None) -> list[tuple[str, str]]:
    """Read a .txt file (one text per line) or a .tsv file and return (id, text) pairs."""
    lines = [l for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]
    if not lines:
        return []
    if not any("\t" in l for l in lines[:5]):
        return [(str(i), l) for i, l in enumerate(lines, start=1)]

    header = lines[0].split("\t")
    has_header = header[0].lower() in ID_COLUMNS or (col is not None and col in header)
    if col is not None and col.isdigit():
        idx = int(col)
    elif col is not None:
        if col not in header:
            raise ValueError(f"Column '{col}' not found in TSV header: {header}")
        idx = header.index(col)
    else:
        idx = next((header.index(c) for c in TEXT_COLUMNS if has_header and c in header),
                   1 if len(header) >= 2 else 0)
    entries = []
    for i, line in enumerate(lines[1 if has_header else 0:], start=1):
        parts = line.split("\t")
        if idx < len(parts):
            entries.append((parts[0].strip() if idx > 0 else str(i), parts[idx]))
    return entries


def serialize_output(data: Any, *, jsonl: bool = False, compact: bool = False) -> str:
    if jsonl:
        items = data if isinstance(data, list) else [data]
        return "\n".join(json.dumps(item, ensure_ascii=False) for item in items)
    return json.dumps(data, ensure_ascii=False, indent=None if compact else 2)
