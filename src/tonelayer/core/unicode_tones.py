"""Language-agnostic Unicode helpers for tonal diacritics."""

from __future__ import annotations

import re
import unicodedata

# Standard tonal combining marks (Unicode NFD) -> tone code
DEFAULT_COMBINING_TONES: dict[str, str] = {
    "\u0301": "H",   # COMBINING ACUTE ACCENT (high)
    "\u0300": "L",   # COMBINING GRAVE ACCENT (low)
    "\u030c": "LH",  # COMBINING CARON (rising)
    "\u0306": "LH",  # COMBINING BREVE (common typing variant for caron)
    "\u0302": "HL",  # COMBINING CIRCUMFLEX ACCENT (falling)
    "\u0304": "M",   # COMBINING MACRON (mid)
}

DEFAULT_TONE_PRIORITY: tuple[str, ...] = (
    "\u030c",
    "\u0306",
    "\u0302",
    "\u0301",
    "\u0300",
    "\u0304",
)

# Stray spaces directly before a combining mark (e.g. "bɛ ́" -> "bɛ́")
_STRAY_COMBINING_RE = re.compile(r"(?<=\S)[ \t]+([\u0300-\u036f]+)")

# Default lexical tokenizer (Unicode letters + combining marks + internal apostrophes/hyphens)
DEFAULT_WORD_RE = re.compile(
    r"[^\W\d_][\w\u0300-\u036f'’-]*(?<!['’-])|[^\W\d_][\u0300-\u036f]*",
    re.UNICODE,
)


def clean_stray_diacritics(text: str) -> str:
    """Attach combining marks preceded by stray whitespace back to their base character."""
    return _STRAY_COMBINING_RE.sub(r"\1", text)


def strip_combining_marks(word: str) -> str:
    """Remove all Unicode combining marks (NFD) and lowercase the string."""
    nfd = unicodedata.normalize("NFD", word.lower().replace("’", "'"))
    return "".join(c for c in nfd if unicodedata.category(c) != "Mn")


def iter_graphemes(
    word: str,
    char_map: dict[str, str] | None = None,
) -> list[tuple[str, str, list[str]]]:
    """Split a word into graphemes: (nfc_text, normalized_base_char, combining_marks)."""
    nfd = unicodedata.normalize("NFD", word)
    graphemes: list[tuple[str, str, list[str]]] = []

    i = 0
    n = len(nfd)
    while i < n:
        base = nfd[i]
        marks: list[str] = []
        i += 1
        while i < n and unicodedata.category(nfd[i]) == "Mn":
            marks.append(nfd[i])
            i += 1
        raw = base + "".join(marks)
        nfc = unicodedata.normalize("NFC", raw)
        base_lower = base.lower()
        if char_map and base_lower in char_map:
            base_lower = char_map[base_lower]
        graphemes.append((nfc, base_lower, marks))

    return graphemes


def classify_combining_marks(
    marks: list[str],
    combining_map: dict[str, str] | None = None,
    priority: tuple[str, ...] = DEFAULT_TONE_PRIORITY,
) -> tuple[str | None, bool]:
    """Classify NFD combining marks into (graphic_tone, explicit)."""
    mapping = combining_map if combining_map is not None else DEFAULT_COMBINING_TONES
    for mark in priority:
        if mark in marks and mark in mapping:
            return mapping[mark], True
    for mark in marks:
        if mark in mapping:
            return mapping[mark], True
    return None, False


def preserve_initial_case(original: str, canonical: str) -> str:
    """Preserve an initial uppercase letter if the original token was capitalized."""
    if original and original[0].isupper() and canonical:
        return canonical[0].upper() + canonical[1:]
    return canonical
