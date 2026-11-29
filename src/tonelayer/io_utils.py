"""Input/output helpers (.txt, .tsv, JSON, JSONL) and TTS QA report formatting."""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path
from typing import Any

from tonelayer.adapters.base import LanguageAdapter
from tonelayer.models import UtteranceAnnotation


def parse_input_file(
    path: Path,
    *,
    col: str | None = None,
) -> list[tuple[str | None, str]]:
    """Read a .txt or .tsv file and return a list of (optional_id, text) tuples."""
    raw_lines = path.read_text(encoding="utf-8").splitlines()
    non_empty = [line for line in raw_lines if line.strip()]
    if not non_empty:
        return []

    has_tabs = any("\t" in line for line in non_empty[:5])
    if not has_tabs:
        return [(str(idx), line) for idx, line in enumerate(non_empty, start=1)]

    first_cols = non_empty[0].split("\t")
    rows_start = 0
    text_col_idx: int

    if col is not None:
        if col.isdigit():
            text_col_idx = int(col)
            if first_cols[0].lower() in ("id", "no", "num"):
                rows_start = 1
        elif col in first_cols:
            text_col_idx = first_cols.index(col)
            rows_start = 1
        else:
            raise ValueError(f"Column '{col}' not found in TSV header: {first_cols}")
    else:
        if first_cols[0].lower() in ("id", "no", "num") and len(first_cols) >= 2:
            rows_start = 1
            for preferred in ("text", "transcription", "normalized_text", "fon_corrige", "fon"):
                if preferred in first_cols:
                    text_col_idx = first_cols.index(preferred)
                    break
            else:
                text_col_idx = 1
        else:
            text_col_idx = 1 if len(first_cols) >= 2 else 0

    entries: list[tuple[str | None, str]] = []
    for idx, line in enumerate(non_empty[rows_start:], start=1):
        parts = line.split("\t")
        if text_col_idx >= len(parts):
            continue
        entry_id = parts[0].strip() if text_col_idx > 0 else str(idx)
        entries.append((entry_id, parts[text_col_idx]))

    return entries


def format_qa_report(
    results: list[UtteranceAnnotation],
    adapter: LanguageAdapter,
) -> str:
    """Build a multi-utterance TTS QA summary report."""
    tot_syl = sum(r.tts_qa.syllable_count for r in results)
    tot_res = sum(r.tts_qa.resolved_count for r in results)
    tot_unmarked = sum(r.tts_qa.unmarked_vowel_count for r in results)
    tot_unmarked_res = sum(r.tts_qa.unmarked_resolved_count for r in results)
    tot_restored = sum(r.tts_qa.accents_restored_count for r in results)
    tot_conflicts = sum(r.tts_qa.conflict_count for r in results)
    tot_ready = sum(1 for r in results if r.tts_qa.tts_ready)

    oov_counter: Counter[str] = Counter()
    source_counter: Counter[str] = Counter()
    conv_counter: Counter[str] = Counter()

    for r in results:
        conv_counter[r.tts_qa.detected_convention] += 1
        for w in r.words:
            for s in w.syllables:
                source_counter[s.source] += 1
        for oov in r.tts_qa.oov_words:
            oov_counter[adapter.normalize_key(oov)] += 1

    pct_res = (100.0 * tot_res / tot_syl) if tot_syl else 100.0
    pct_unmarked = (100.0 * tot_unmarked / tot_syl) if tot_syl else 0.0
    pct_unmarked_res = (100.0 * tot_unmarked_res / tot_unmarked) if tot_unmarked else 100.0

    lines = [
        f"=== TTS QA Report ({adapter.lang_name} [{adapter.lang_code}]) ===",
        f"Utterances analyzed        : {len(results)} (TTS-ready: {tot_ready}/{len(results)})",
        f"Total syllables            : {tot_syl}",
        f"Resolved syllables         : {tot_res}/{tot_syl} ({pct_res:.1f}%)",
        f"Unmarked vowels            : {tot_unmarked}/{tot_syl} ({pct_unmarked:.1f}%)",
        f"  -> resolved by rules     : {tot_unmarked_res}/{tot_unmarked} ({pct_unmarked_res:.1f}%)",
        f"Restored accents           : {tot_restored}",
        f"Detected conflicts         : {tot_conflicts}",
        f"Detected conventions       : {dict(conv_counter.most_common())}",
        f"Source breakdown           : {dict(source_counter.most_common())}",
        f"Top 15 unresolved OOVs     : {oov_counter.most_common(15)}",
    ]
    return "\n".join(lines)


def serialize_output(
    data: Any,
    *,
    jsonl: bool = False,
    compact: bool = False,
) -> str:
    """Serialize output as JSON (pretty or compact) or JSON Lines (one JSON object per line)."""
    if jsonl:
        items = data if isinstance(data, list) else [data]
        return "\n".join(json.dumps(item, ensure_ascii=False) for item in items)
    indent = None if compact else 2
    return json.dumps(data, ensure_ascii=False, indent=indent)
