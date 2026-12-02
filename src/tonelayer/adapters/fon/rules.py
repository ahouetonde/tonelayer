"""The rules of the Fongbe adapter, each with the reference that supports it.

Three groups:
  syllable  how a written word is cut into syllables;
  tone      which tone the orthography writes on each syllable;
  surface   how the written tone changes when pronounced (applied only on request).
"""

from __future__ import annotations

from tonelayer.models import Rule, SyllableAnnotation

ALPHABET = "CENALA, Alphabet des langues nationales du Bénin (1975, rev. 1990 and 2008)"
GRAMMAR = ("Lefebvre & Brousseau (2002), A Grammar of Fongbe, chapter 2, as summarised in the tone "
           "section of the Wikipedia article 'Fon language'; to be checked against the grammar")
PRACTICAL = "Segurola & Rassinoux (2000), Dictionnaire fon-français: the low tone is not written"

RULES: tuple[Rule, ...] = (
    Rule("FON-S1", "syllable",
         "A syllable is one vowel with the consonants written before it. Two vowels in a row are "
         "two syllables (lɛ́ɛ = lɛ́ + ɛ).", ALPHABET),
    Rule("FON-S2", "syllable",
         "An n written after a, ɛ, i, ɔ or u marks a nasal vowel and belongs to the same syllable, "
         "at the end of a word or before a consonant other than y (tɔn, kan-ɖé; but nya, a-nyi). "
         "After m, n or ny the vowel is already nasal and no n is written.", ALPHABET),
    Rule("FON-S3", "syllable",
         "A hyphen separates two parts that are cut independently. An elided consonant stays with "
         "the vowel that follows the apostrophe (ɖ'é is one syllable).", ALPHABET),
    Rule("FON-T1", "tone", "An acute accent writes a high tone (H).", ALPHABET),
    Rule("FON-T2", "tone", "A grave accent writes a low tone (L).", ALPHABET),
    Rule("FON-T3", "tone",
         "A caron writes a rising tone (LH). The breve is read as a caron.", ALPHABET),
    Rule("FON-T4", "tone", "A circumflex writes a falling tone (HL).", ALPHABET),
    Rule("FON-T5", "tone", "A macron writes a mid tone (M).", ALPHABET),
    Rule("FON-T6", "tone",
         "A vowel without accent carries a low tone (L): the practical orthography does not "
         "write the low tone.", PRACTICAL),
    Rule("FON-P1", "surface",
         "Inside a word, a rising tone that follows a high tone is pronounced high.",
         GRAMMAR, experimental=True),
    Rule("FON-P2", "surface",
         "Inside a word, a rising tone that precedes a high tone is pronounced low.",
         GRAMMAR, experimental=True),
    Rule("FON-P3", "surface",
         "Inside a word, a low tone between two high tones is pronounced high and the next high "
         "tone is lowered by one step (downstep, written !H).", GRAMMAR, experimental=True),
    Rule("FON-P4", "surface",
         "Ouidah variety: rising and falling tones are pronounced mid (M).",
         GRAMMAR, experimental=True),
)

# Described in the grammars but not applied, and why.
NOT_APPLIED: tuple[tuple[str, str], ...] = (
    ("A high tone is pronounced rising after a voiced consonant.",
     "The orthography already writes this rising tone with a caron (mǐ, nǔ, azɔ̌). Applying the "
     "rule to every acute accent would contradict the text."),
    ("In a phrase, a high tone lasts until the last syllable, and a final low tone becomes falling.",
     "The rule works inside a phonological phrase (subject and verb, verb and object). The limits "
     "of these phrases depend on syntax and cannot be read from the spelling."),
)

VARIETIES = ("ouidah",)


def apply_surface_rules(
    words: list[list[SyllableAnnotation]], *, variety: str | None = None
) -> None:
    """Apply FON-P1 to FON-P4, word by word, in place."""
    for syls in words:
        n = len(syls)
        for i in range(1, n):
            if syls[i].tone == "LH" and syls[i - 1].tone == "H":
                syls[i].tone = "H"
                syls[i].rules.append("FON-P1")
        for i in range(n - 1):
            if syls[i].tone == "LH" and syls[i + 1].tone == "H":
                syls[i].tone = "L"
                syls[i].rules.append("FON-P2")
        for i in range(1, n - 1):
            if syls[i].tone == "L" and syls[i - 1].tone in ("H", "!H") and syls[i + 1].tone == "H":
                syls[i].tone = "H"
                syls[i].rules.append("FON-P3")
                syls[i + 1].tone = "!H"
                syls[i + 1].rules.append("FON-P3")
        if variety == "ouidah":
            for s in syls:
                if s.tone in ("LH", "HL"):
                    s.tone = "M"
                    s.rules.append("FON-P4")
