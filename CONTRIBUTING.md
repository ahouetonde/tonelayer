# Contributing to tonelayer

Contributions are warmly welcomed — **whether you are a developer, linguist, researcher, or native speaker**.

There are **3 main ways** to contribute to `tonelayer`:

1. **Fix an existing rule** (lexicon, contextual disambiguation, syllabification, or conflict handling)
2. **Provide an academic or official reference** to support or refine a rule
3. **Propose or implement a new tonal language**

---

## 1. Fix an Existing Rule

Spotted a wrong tone prediction, a false conflict, an ambiguous minimal pair mistakenly placed in the unambiguous lexicon, or an overly broad context rule?

### Without writing code (via GitHub Issue)
Open an issue using the **"1. Fix an existing rule"** template and include:
- the target language (`fon`, etc.);
- the exact word or sentence;
- the current output produced by `tonelayer`;
- the expected output and linguistic justification (with a citation if available in `resources/<lang>/REFERENCES.md`).

### Via Pull Request
1. Update the relevant language adapter (e.g. `src/tonelayer/adapters/fon/lexicon.py`, `context_rules.py`, or `adapter.py`).
2. Add a regression test in `tests/test_<lang>_adapter.py`.
3. Verify that all unit tests pass:
   ```bash
   PYTHONPATH=src python3 -m unittest discover -s tests -v
   ```

---

## 2. Provide an Academic or Official Reference

High-quality tonal annotation for TTS relies on **verifiable linguistic sources** (grammars, dictionaries, theses, phonology papers, and official national orthography standards).

You can contribute without writing code by:
- opening an issue using the **"2. Provide an academic or official reference"** template (you can paste a URL/DOI or attach an open-access PDF/document directly);
- or submitting a Pull Request that adds:
  - the bibliographic citation and URL/DOI to `resources/<lang_code>/REFERENCES.md` (e.g. [resources/fon/REFERENCES.md](resources/fon/REFERENCES.md));
  - and, if the document is **openly redistributable** (< 15 MB), the PDF or Markdown summary under `resources/<lang_code>/` (see [resources/README.md](resources/README.md)).

Especially valuable references include:
- descriptions of tone inventories (underlying lexical tones vs. surface phonetic realizations);
- tone sandhi, downstep, and consonant-tone interaction rules (e.g. depressor consonants);
- official orthography standards and diacritic marking conventions;
- verified tonal minimal pairs and reference dictionaries.

---

## 3. Propose a New Language

### Option A — Propose the language (no code required)
Open an issue using the **"3. Propose a new language"** template with:
- the language name and ISO 639-3 code (e.g. `yor`, `ewe`, `guw`, `ibo`, `lin`, `vie`);
- its tone inventory and orthographic marking conventions;
- example minimal pairs and test sentences;
- available academic/official references or open lexicons.

### Option B — Implement a Language Adapter (Pull Request or external plugin)

#### 1. Create the adapter package
Create `src/tonelayer/adapters/<iso_639_3>/` containing:
- `adapter.py`: your `<Lang>Adapter(LanguageAdapter)` subclass;
- `lexicon.py` *(optional)*: unambiguous tonal lexicon;
- `context_rules.py` *(optional)*: contextual disambiguation rules for minimal pairs/triplets;
- `__init__.py`: exports `<Lang>Adapter`.

#### 2. Implement the `LanguageAdapter` contract
Only `lang_code`, `lang_name`, and `syllabify()` are **required** to get started (see [examples/custom_adapter_example.py](examples/custom_adapter_example.py)):

```python
from tonelayer.adapters.base import LanguageAdapter
from tonelayer.models import GraphicSyllable


class EweAdapter(LanguageAdapter):
    lang_code = "ewe"
    lang_name = "Eʋegbe (Ewe)"
    aliases = ("ewegbe", "eʋegbe")

    tone_names = {"H": "high", "L": "low", "LH": "rising", "HL": "falling", "M": "mid"}
    unmarked_candidates = ("L", "M")
    default_unmarked_tone = "L"
    canonical_unmarked_tone = "L"

    def syllabify(self, word: str) -> list[GraphicSyllable]:
        ...
```

Optional hooks you can override as needed:
- `normalize_key(word)`: normalize language-specific orthographic variants (e.g. `ð -> ɖ`, `ε -> ɛ`).
- `build_default_lexicon()` and `lookup_lexicon(word, lexicon)`: unambiguous lexicon + productive morphology.
- `is_ambiguous(base)`, `ambiguous_forms(base)`, `resolve_context(tokens, bases, index, text=...)`: contextual disambiguation.
- `classify_f0(f0_median_st, slope_st)` and `is_audio_text_conflict(text_tone, audio_tone)`: language-specific F0 calibration and surface tolerances.
- `detect_convention(syllables)`: orthographic convention detection.

#### 3. Register the adapter
- **Built into this repo**: register it in `src/tonelayer/adapters/registry.py`, add the entry in `pyproject.toml` under `[project.entry-points."tonelayer.adapters"]`, and create `resources/<iso_639_3>/REFERENCES.md`.
- **As a standalone third-party pip package**: expose the entry point in your `pyproject.toml`:
  ```toml
  [project.entry-points."tonelayer.adapters"]
  ewe = "tonelayer_ewe:EweAdapter"
  ```
  `tonelayer --lang ewe` will automatically discover it after `pip install`.

#### 4. Write unit tests
Add `tests/test_<lang>_adapter.py` covering:
- syllabification (simple vowels, nasal vowels, long/double vowels, elisions, syllabic nasals);
- unmarked OOV vowels (must remain `tone=None`, `source="unresolved"` by default);
- lexicon accent restoration and conflict detection;
- key contextual disambiguation rules;
- zero overlap between the unambiguous lexicon and ambiguous forms.

Run the test suite before opening your Pull Request:

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
```
