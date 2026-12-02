<div align="center">

# tonelayer

**Text in → Tones out.**

*An open, rule-based tone annotator for tonal languages · Zero dependencies · One pluggable adapter per language*

[![CI](https://github.com/ahouetonde/tonelayer/actions/workflows/ci.yml/badge.svg)](https://github.com/ahouetonde/tonelayer/actions/workflows/ci.yml)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/license-MIT-2ea44f.svg)](LICENSE)
[![Zero Dependencies](https://img.shields.io/badge/dependencies-0-blueviolet)](#quick-start)
[![Languages](https://img.shields.io/badge/adapters-fon%20%28Fongbe%29-orange)](#supported-languages)

[What it does](#what-it-does) ·
[How it works](#how-it-works) ·
[Supported languages](#supported-languages) ·
[Quick start](#quick-start) ·
[Add a language](#plugging-in-a-new-language) ·
[Contributing](#contributing)

</div>

---

## What it does

Give **`tonelayer`** a sentence in a tonal language. It returns the tone of every syllable.

```bash
$ tonelayer --lang fon "Mɛjitɔ́ azɔ̌mɛví lɛ́ tɔn kplé ɖo síbígbe"
L-L-H L-LH-L-H H L H L H-H-L
```

One input, one output. In between there is only a set of **linguistic rules**, each with an
identifier and a reference, so every tone can be traced to the rule that produced it.

`tonelayer` is a **generic engine**, not a Fongbe tool. The engine knows nothing about any
language: a language is an **adapter**, a small class that states its rules. Fongbe is the first
adapter. Yoruba, Ewe, Gungbe, Igbo or any other tonal language can be added by anyone, in this
repository or as a separate package, without touching the engine.

> [!IMPORTANT]
> **Rules, not a dictionary.**
> `tonelayer` holds no word list. A rule is a statement about the language (how a word is cut
> into syllables, which tone an accent writes, how a written tone is pronounced), never about one
> word. The same text always gives the same tones.

---

## How it works

```mermaid
flowchart LR
    A["Input text<br/>(sentence, .txt or .tsv)"] --> B["Language adapter<br/>1. Syllable rules<br/>2. Tone-mark rules<br/>3. Surface rules (optional)"]
    B --> C["Output<br/>Tone string<br/>or JSON with the rule<br/>behind each tone"]
```

1. **Cut into syllables.** The adapter splits each word with the syllable rules of its language
   (nasal vowels, vowel sequences, elision, hyphens).
2. **Read the written tone.** Each tone mark maps to a tone through a numbered rule (`H` acute,
   `L` grave, `LH` caron, `HL` circumflex, `M` macron). The adapter also states which tone a
   vowel without accent carries. If the orthography does not say, the answer is `?`, never a guess.
3. **Derive the pronounced tone** (optional, `--surface`). The adapter can apply the tone
   processes of the language (assimilation, downstep, dialect variants) to go from what is
   written to what is said.

The engine (`src/tonelayer/core/`) is language-agnostic. Everything specific to a language lives
in its adapter (`src/tonelayer/adapters/<lang>/`).

---

## Supported languages

| ISO 639-3 | Language | Aliases | Rules | References |
|---|---|---|---|---|
| `fon` | **Fongbe (Fon)** | `fongbe`, `fongbè`, `fɔngbe` | 3 syllable rules, 6 tone-mark rules, 4 surface rules (experimental), Ouidah variety | [resources/fon/REFERENCES.md](resources/fon/REFERENCES.md) |
| *yours* | *the next one* | | | [Add a language](#plugging-in-a-new-language) |

> [!TIP]
> Want to plug in **Yoruba (`yor`)**, **Ewe (`ewe`)**, **Gungbe (`guw`)**, **Igbo (`ibo`)** or
> another tonal language? A complete Yoruba adapter fits in 50 lines:
> [examples/custom_adapter_example.py](examples/custom_adapter_example.py).

---

## Quick start

### Installation

Python 3.10+ only, **zero external dependencies**:

```bash
pip install -e .
```

### CLI

```bash
# Text in, tones out
tonelayer --lang fon "Mɛjitɔ́ azɔ̌mɛví lɛ́ tɔn kplé ɖo síbígbe"
# -> L-L-H L-LH-L-H H L H L H-H-L

# Structured JSON: syllables, tones, and the rule behind each tone
tonelayer --lang fon --json "azɔ̌ ɖé"

# Process a .txt or .tsv file (one line per text: id, tab, tones)
tonelayer --lang fon -i examples/sample_fon.tsv -o tones.tsv

# Pronounced tones instead of written tones
tonelayer --lang fon --surface "hwevísatɔ́"
# -> L-H-H-!H

# The rules of a language, with their references
tonelayer --lang fon --rules

# List the installed language adapters
tonelayer --list-langs
```

### Python API

```python
from tonelayer import ToneAnnotator, tones

tones("Mɛjitɔ́ azɔ̌mɛví lɛ́ tɔn", lang="fon")
# 'L-L-H L-LH-L-H H L'

result = ToneAnnotator(lang="fon").annotate("azɔ̌ ɖé")
for word in result.words:
    for s in word.syllables:
        print(s.syllable, s.tone, s.rules)
# a   L   ['FON-T6']
# zɔ̌  LH  ['FON-T3']
# ɖé  H   ['FON-T1']
```

---

## Output format

Syllables of a word are joined by `-`, words are separated by a space.

| Code | Tone |
|---|---|
| `H` | high |
| `L` | low |
| `LH` | rising |
| `HL` | falling |
| `M` | mid |
| `!H` | high lowered by one step (downstep), pronounced tones only |
| `?` | the orthography of the language does not say |

<details>
<summary><strong>Click to view the JSON output</strong></summary>

```json
{
  "lang": "fon",
  "text": "azɔ̌ ɖé",
  "level": "written",
  "tones": "L-LH H",
  "words": [
    {
      "word": "azɔ̌",
      "profile": "L-LH",
      "syllables": [
        {"syllable": "a", "vowel": "a", "depressor": false, "written": null, "tone": "L", "rules": ["FON-T6"]},
        {"syllable": "zɔ̌", "vowel": "ɔ̌", "depressor": true, "written": "LH", "tone": "LH", "rules": ["FON-T3"]}
      ]
    },
    {
      "word": "ɖé",
      "profile": "H",
      "syllables": [
        {"syllable": "ɖé", "vowel": "é", "depressor": true, "written": "H", "tone": "H", "rules": ["FON-T1"]}
      ]
    }
  ]
}
```

</details>

---

## The Fongbe adapter

The first adapter, and the model for the next ones. `tonelayer --lang fon --rules` prints this
list; the code is in `src/tonelayer/adapters/fon/`.

<details>
<summary><strong>Click to view the 13 rules</strong></summary>

**Cutting into syllables**

| Rule | Statement |
|---|---|
| FON-S1 | A syllable is one vowel with the consonants written before it. Two vowels in a row are two syllables (`lɛ́ɛ` = `lɛ́` + `ɛ`). |
| FON-S2 | An `n` written after `a`, `ɛ`, `i`, `ɔ` or `u` marks a nasal vowel and stays in the syllable, at the end of a word or before a consonant other than `y` (`tɔn`, `kan-ɖé`, but `a-nyi`). |
| FON-S3 | A hyphen separates two parts that are cut independently. An elided consonant stays with the vowel after the apostrophe (`ɖ'é`). |

**Reading the written tone**

| Rule | Statement |
|---|---|
| FON-T1 | An acute accent writes a high tone. |
| FON-T2 | A grave accent writes a low tone. |
| FON-T3 | A caron writes a rising tone. The breve is read as a caron. |
| FON-T4 | A circumflex writes a falling tone. |
| FON-T5 | A macron writes a mid tone. |
| FON-T6 | A vowel without accent carries a low tone: the practical orthography does not write the low tone. |

**From the written tone to the pronounced tone** (`--surface`, experimental)

| Rule | Statement |
|---|---|
| FON-P1 | Inside a word, a rising tone that follows a high tone is pronounced high. |
| FON-P2 | Inside a word, a rising tone that precedes a high tone is pronounced low. |
| FON-P3 | Inside a word, a low tone between two high tones is pronounced high, and the next high tone is lowered by one step. |
| FON-P4 | Ouidah variety (`--variety ouidah`): rising and falling tones are pronounced mid. |

</details>

Known limits, each of them an open invitation to contribute:

- **Missing accents are not restored.** `Mɛjitɔ azɔmɛvi`, typed without accents, is read as
  written: all low. In Fongbe the tone belongs to the word (`xwe` and `xwé` are two words), so no
  rule can find it from the letters alone.
- **Foreign words are read like any other word.** Remove French or English words first if the
  tones matter.
- **The surface rules are experimental.** They follow the description of Fongbe phonology by
  Lefebvre and Brousseau as summarised in secondary sources, apply inside a word only, and have
  not been checked against recordings. Two rules of the grammar are left out on purpose: the high
  tone pronounced rising after a voiced consonant (the orthography already writes it with a
  caron), and the spreading of the high tone across a phrase (its limits depend on syntax).

---

## Plugging in a new language

Subclass `tonelayer.LanguageAdapter`, state the rules, register it. The engine, the CLI, the JSON
output and `--rules` then work for your language with no other change.

```python
from tonelayer import GraphicSyllable, LanguageAdapter, Rule, register_adapter

@register_adapter
class YorubaAdapter(LanguageAdapter):
    lang_code = "yor"
    lang_name = "Yorùbá"
    aliases = ("yoruba",)
    tone_names = {"H": "high", "M": "mid", "L": "low"}
    mark_rules = {"H": "YOR-T1", "L": "YOR-T2"}   # which rule reads which accent
    unmarked_tone = "M"                            # None if the orthography does not settle it
    unmarked_rule = "YOR-T3"
    rules = (
        Rule("YOR-T1", "tone", "An acute accent writes a high tone.", "Standard Yoruba orthography"),
        ...
    )

    def syllabify(self, word: str) -> list[GraphicSyllable]:
        ...
```

What an adapter provides:

| Part | Required | Purpose |
|---|---|---|
| `syllabify(word)` | yes | the syllable rules of the language |
| `mark_rules`, `unmarked_tone`, `unmarked_rule` | yes | how the orthography writes tone |
| `rules` | yes | every rule, with its statement and its reference |
| `apply_surface_rules(...)`, `varieties` | no | pronounced tones and dialect variants |

An adapter can live in this repository, or in its own pip package that registers itself through
`pyproject.toml`:

```toml
[project.entry-points."tonelayer.adapters"]
yor = "tonelayer_yoruba:YorubaAdapter"
```

---

## Contributing

Developers, linguists, researchers and native speakers are all welcome. Choose one of the
**3 contribution tracks** via the [GitHub issue templates](https://github.com/ahouetonde/tonelayer/issues/new/choose):

| Track | What to contribute | Where it lives |
|---|---|---|
| **1. Fix or add a rule** | Report a wrong tone, refine a syllable or tone rule, check an experimental rule against recordings | `src/tonelayer/adapters/<lang>/` & `tests/` |
| **2. Provide an academic / official reference** | Share papers, grammars, official orthographies or open-access PDFs backing up a rule | `resources/<lang>/REFERENCES.md` & `resources/<lang>/` |
| **3. Propose a new language** | Submit a language spec (tone inventory, orthography, sources) or implement a `LanguageAdapter` | `src/tonelayer/adapters/<lang>/` |

See [CONTRIBUTING.md](CONTRIBUTING.md) and [resources/README.md](resources/README.md) for details.

---

## Repository layout

<details>
<summary><strong>Click to view directory tree</strong></summary>

```text
tonelayer/
├── .github/
│   ├── ISSUE_TEMPLATE/         # 3 contribution forms (rules, references, new languages)
│   ├── workflows/ci.yml        # GitHub Actions CI
│   └── PULL_REQUEST_TEMPLATE.md
├── src/tonelayer/
│   ├── models.py               # Typed dataclasses (Rule, Syllable, Word, Utterance)
│   ├── io_utils.py             # .txt/.tsv reader, TSV/JSON/JSONL writer
│   ├── cli.py                  # `tonelayer` CLI
│   ├── core/
│   │   ├── unicode_tones.py    # NFD/NFC normalization & combining tone marks
│   │   └── pipeline.py         # Language-agnostic text-to-tones engine
│   └── adapters/
│       ├── base.py             # Abstract LanguageAdapter interface
│       ├── registry.py         # Registry + entry_points plugin discovery
│       └── fon/                # Fongbe adapter (adapter, rules)
├── resources/
│   ├── README.md               # Resource guidelines (links vs. open-access PDFs)
│   └── fon/REFERENCES.md       # Academic & official references for Fongbe
├── examples/
│   ├── sample_fon.tsv
│   └── custom_adapter_example.py
└── tests/
```

</details>

---

## Testing

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

---

## License

Distributed under the **MIT License**. See [LICENSE](LICENSE) for details.
