# Contributing to tonelayer

Developers, linguists and native speakers are all welcome. There are three ways to help.

## 1. Correct or add a rule

A rule is a statement about the language, not about one word: how syllables are cut, which tone
an accent writes, how a written tone is pronounced. If a tone comes out wrong, the question is
which rule is wrong or missing.

1. Open an issue with the text, the tones you get and the tones you expect.
2. Change the rule in the adapter (`src/tonelayer/adapters/<lang>/rules.py` or `adapter.py`).
3. Give its statement and its reference in the `RULES` list, and add a test in `tests/`.

A rule that cannot be stated without listing words does not belong here. Word lists and accent
restoration are the job of a dictionary.

## 2. Bring a reference

Grammars, phonological descriptions and official orthographies are what the rules rest on. Add
them to `resources/<lang>/REFERENCES.md` and say which rule they support, contradict or would
allow adding. Open-access PDFs can be stored next to that file. Checking an experimental rule
against the source it claims is especially useful.

## 3. Add a language

Either open an issue describing the language (tones, how the orthography writes them, tone of a
vowel without accent, references), or write the adapter:

- subclass `LanguageAdapter` and implement `syllabify(word)`;
- declare `mark_rules`, `unmarked_tone` and `unmarked_rule`. Leave `unmarked_tone` to `None` if
  the orthography does not say which tone an unmarked vowel carries: the tool answers `?`;
- list every rule in `rules`, with its reference;
- optionally implement `apply_surface_rules` for pronounced tones, and mark those rules
  experimental until they are checked against recordings.

`examples/custom_adapter_example.py` is a complete small adapter. An adapter can live in this
repository or in its own package, registered through the `tonelayer.adapters` entry point.

## Checks before a pull request

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
```
