<div align="center">

# tonelayer

**Text in → Tones out.**

*Simple, extensible tonal annotation for tonal languages · Zero dependencies · Pluggable language adapters*

[![CI](https://github.com/ahouetonde/tonelayer/actions/workflows/ci.yml/badge.svg)](https://github.com/ahouetonde/tonelayer/actions/workflows/ci.yml)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/license-MIT-2ea44f.svg)](LICENSE)
[![Zero Dependencies](https://img.shields.io/badge/dependencies-0-blueviolet)](#installation)
[![Languages](https://img.shields.io/badge/adapters-fon%20%28Fongbe%29-orange)](#supported-languages)

[What it does](#-what-it-does) ·
[Quick Start](#-quick-start) ·
[How it works](#-how-it-works) ·
[Output Format](#-output-format) ·
[Add a Language](#-plugging-in-a-new-language) ·
[Contributing](#-contributing)

</div>

---

## ⚡ What it does

Give **`tonelayer`** a text sentence in a tonal language (even with missing accents). It outputs the **syllable-by-syllable tone sequence**, the **normalized text**, and tells you which tones are **verified** vs. **unknown (`?`)**.

```bash
$ tonelayer --lang fon --tones-only "Mɛjitɔ́ azɔ̌mɛví lɛ́ tɔn kplé ɖo síbígbe"
L-L-H L-LH-L-H H L H L H-H-L
```

It even restores omitted accents using the language's lexicon and context rules:

```text
Input           :  Mɛjitɔ  azɔmɛvi   lɛ  tɔn  kplé  ɖo  sibigbe
Normalized text :  Mɛjitɔ́ azɔ̌mɛví  lɛ́ tɔn  kplé  ɖo  síbígbe
Tones           :  L-L-H   L-LH-L-H  H   L    H     L   H-H-L
```

> [!IMPORTANT]
> **Why not just read diacritics?**
> In real transcriptions (especially for TTS datasets), ~50% of vowels have no written accent — mixing true low tones, mid tones, and forgotten accents. Instead of blindly labeling every unmarked vowel `L`, `tonelayer` checks the lexicon and context rules, and marks anything still unknown as `?` (`unresolved`).

---

## 🔍 How it works

```mermaid
flowchart LR
    A["Input Text<br/>(sentence, .txt, or .tsv)"] --> B["Language Adapter<br/>1. Syllabifier & Diacritics<br/>2. Unambiguous Lexicon<br/>3. Context Rules"]
    B --> C["Output<br/>Tones (text or JSON)<br/>+ Normalized Text<br/>+ QA Metrics"]
```

1. **Syllabify & read accents** — splits words into syllables (handling nasal vowels, double vowels, and elisions) and reads Unicode tone marks (`H` acute, `L` grave, `LH` caron, `HL` circumflex, `M` macron).
2. **Verify with lexicon & context** — confirms unmarked tones on known words, restores missing accents, and disambiguates tonal minimal pairs (e.g. `ɖo` / `ɖó`, `yi` / `yí`, `xwe` / `xwé`, `tɔn` / `tɔ́n`).
3. **Never guess on unknowns** — any unmarked vowel in an out-of-lexicon word stays `null` (`?`) with explicit candidates (`["L", "M"]`), and conflicts between written accents and rules are flagged in `tts_qa`.

---

## 🌍 Supported Languages

| ISO 639-3 | Language | Aliases | Built-in Coverage | References |
|---|---|---|---|---|
| `fon` | **Fongbe (Fon)** | `fongbe`, `fongbè`, `fɔngbe` | Syllabifier, ~520 unambiguous words, `-gɔ́` ordinals, 65 contextual minimal pairs/triplets, depressor consonant flags | [resources/fon/REFERENCES.md](resources/fon/REFERENCES.md) |

> [!TIP]
> Want to plug in **Yoruba (`yor`)**, **Ewe (`ewe`)**, **Gungbe (`guw`)**, **Igbo (`ibo`)**, or another tonal language? See the 60-line working Yoruba example in [examples/custom_adapter_example.py](examples/custom_adapter_example.py).

---

## 🚀 Quick Start

### Installation

Python 3.10+ only — **zero external dependencies**:

```bash
pip install -e .
```

### CLI

```bash
# Plain text output (text in -> tones out)
tonelayer --lang fon --tones-only "Mɛjitɔ́ azɔ̌mɛví lɛ́ tɔn kplé ɖo síbígbe"
# -> L-L-H L-LH-L-H H L H L H-H-L

# Structured JSON output (syllables, tones, sources, conflicts, QA)
tonelayer --lang fon "Mɛjitɔ azɔmɛvi lɛ tɔn kplé ɖo sibigbe"

# Process a .txt or .tsv file and print a QA summary report
tonelayer --lang fon -i examples/sample_fon.tsv -o output.json --report

# Export JSON Lines + custom lexicon for TTS dataset preparation
tonelayer --lang fon -i dataset.tsv --col text --lexicon extra.tsv --jsonl -o tones.jsonl --report

# List available language adapters
tonelayer --list-langs
```

### Python API

```python
from tonelayer import ToneAnnotator

annotator = ToneAnnotator(lang="fon")
result = annotator.annotate("Mɛjitɔ azɔmɛvi lɛ tɔn kplé ɖo sibigbe")

print(result.global_profile)
# L-L-H L-LH-L-H H L H L H-H-L

print(result.normalized_text)
# Mɛjitɔ́ azɔ̌mɛví lɛ́ tɔn kplé ɖo síbígbe

print(result.tts_qa.tts_ready, result.tts_qa.resolution_rate)
# True 1.0
```

---

## 📦 Output Format

<details>
<summary><strong>Click to view full JSON output &amp; QA report example</strong></summary>

```json
{
  "lang": "fon",
  "text": "Mɛjitɔ azɔmɛvi lɛ tɔn kplé ɖo sibigbe",
  "normalized_text": "Mɛjitɔ́ azɔ̌mɛví lɛ́ tɔn kplé ɖo síbígbe",
  "global_profile": "L-L-H L-LH-L-H H L H L H-H-L",
  "tones": ["L", "L", "H", "L", "LH", "L", "H", "H", "L", "H", "L", "H", "H", "L"],
  "tts_qa": {
    "syllable_count": 14,
    "resolved_count": 14,
    "unresolved_count": 0,
    "resolution_rate": 1.0,
    "unmarked_vowel_count": 13,
    "unmarked_resolved_count": 13,
    "accents_restored_count": 6,
    "conflict_count": 0,
    "tts_ready": true,
    "detected_convention": "practical_unmarked_low",
    "oov_words": [],
    "conflicts": []
  },
  "words": [
    {
      "word": "Mɛjitɔ",
      "normalized_form": "Mɛjitɔ́",
      "status": "lexicon",
      "syllables": [
        {
          "syllable": "Mɛ",
          "vowel": "ɛ",
          "depressor": false,
          "graphic_tone": null,
          "explicit": false,
          "tone": "L",
          "tone_name": "low",
          "source": "lexicon",
          "confidence": "high",
          "accent_restored": false,
          "conflict": false
        },
        {
          "syllable": "ji",
          "vowel": "i",
          "depressor": true,
          "graphic_tone": null,
          "explicit": false,
          "tone": "L",
          "tone_name": "low",
          "source": "lexicon",
          "confidence": "high",
          "accent_restored": false,
          "conflict": false
        },
        {
          "syllable": "tɔ",
          "vowel": "ɔ",
          "depressor": false,
          "graphic_tone": null,
          "explicit": false,
          "tone": "H",
          "tone_name": "high",
          "source": "lexicon",
          "confidence": "high",
          "accent_restored": true,
          "conflict": false
        }
      ],
      "tones": ["L", "L", "H"],
      "profile": "L-L-H"
    }
  ]
}
```

Sample `--report` output on `examples/sample_fon.tsv`:

```text
=== TTS QA Report (Fongbe (Fon) [fon]) ===
Utterances analyzed        : 5 (TTS-ready: 3/5)
Total syllables            : 109
Resolved syllables         : 107/109 (98.2%)
Unmarked vowels            : 64/109 (58.7%)
  -> resolved by rules     : 62/64 (96.9%)
Restored accents           : 6
Detected conflicts         : 1
Detected conventions       : {'practical_unmarked_low': 4, 'practical_with_distinctive_graves': 1}
Source breakdown           : {'lexicon': 45, 'diacritic+lexicon': 28, 'context': 18, 'diacritic+context': 13, 'diacritic': 3, 'unresolved': 2}
Top 15 unresolved OOVs     : []
```

</details>

---

## 🔌 Plugging in a New Language

Subclass `tonelayer.LanguageAdapter` and register it in Python — or publish it as an installable plugin:

```python
from tonelayer import GraphicSyllable, LanguageAdapter, register_adapter

@register_adapter
class MyLanguageAdapter(LanguageAdapter):
    lang_code = "yor"
    lang_name = "Yorùbá"
    aliases = ("yoruba",)
    tone_names = {"H": "high", "M": "mid", "L": "low"}
    unmarked_candidates = ("M",)

    def syllabify(self, word: str) -> list[GraphicSyllable]:
        ...
```

Or auto-register from a separate pip package via `pyproject.toml`:

```toml
[project.entry-points."tonelayer.adapters"]
yor = "tonelayer_yoruba:YorubaAdapter"
```

---

## 🤝 Contributing

Developers, linguists, researchers, and native speakers are all welcome. Choose one of the **3 contribution tracks** via our [GitHub Issue Templates](https://github.com/ahouetonde/tonelayer/issues/new/choose):

| Track | What to contribute | Where it lives |
|---|---|---|
| **1. Fix an existing rule** | Report a wrong tone, false conflict, ambiguous minimal pair, or refine a syllabification/context rule | `src/tonelayer/adapters/<lang>/` & `tests/` |
| **2. Provide an academic / official reference** | Share papers, grammars, dictionaries, official standards, or open-access PDFs backing up a rule | `resources/<lang>/REFERENCES.md` & `resources/<lang>/` |
| **3. Propose a new language** | Submit a language spec (tone inventory, minimal pairs, sources) or implement a `LanguageAdapter` | `src/tonelayer/adapters/<lang>/` |

See [CONTRIBUTING.md](CONTRIBUTING.md) and [resources/README.md](resources/README.md) for details.

---

## 🗂 Repository Layout

<details>
<summary><strong>Click to view directory tree</strong></summary>

```text
tonelayer/
├── .github/
│   ├── ISSUE_TEMPLATE/         # 3 contribution forms (rules, references, new languages)
│   ├── workflows/ci.yml        # GitHub Actions CI (Python 3.10 – 3.13)
│   └── PULL_REQUEST_TEMPLATE.md
├── src/tonelayer/
│   ├── models.py               # Typed dataclasses (Syllable, Word, Utterance, QA)
│   ├── io_utils.py             # .txt/.tsv reader, JSON/JSONL writer, QA report
│   ├── cli.py                  # `tonelayer` CLI
│   ├── core/
│   │   ├── unicode_tones.py    # NFD/NFC normalization & combining tone marks
│   │   └── pipeline.py         # Language-agnostic text-to-tones engine
│   └── adapters/
│       ├── base.py             # Abstract LanguageAdapter interface
│       ├── registry.py         # Registry + entry_points plugin discovery
│       └── fon/                # Fongbe adapter (adapter, lexicon, context_rules)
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

## 🧪 Testing

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

---

## 📄 License

Distributed under the **MIT License**. See [LICENSE](LICENSE) for details.
