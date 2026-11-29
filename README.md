<div align="center">

# tonelayer

**Multi-layer tonal annotation & TTS dataset QA toolkit for tonal languages**

*Pluggable language adapters · Zero core dependencies · Optional acoustic F0 verification*

[![CI](https://github.com/ahouetonde/tonelayer/actions/workflows/ci.yml/badge.svg)](https://github.com/ahouetonde/tonelayer/actions/workflows/ci.yml)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/license-MIT-2ea44f.svg)](LICENSE)
[![Zero Dependencies](https://img.shields.io/badge/core%20deps-0-blueviolet)](#installation)
[![Languages](https://img.shields.io/badge/adapters-fon%20%28Fongbe%29-orange)](#supported-languages)

[Why tonelayer?](#-why-tonelayer) ·
[Architecture](#-architecture) ·
[Quick Start](#-quick-start) ·
[Output Format](#-output-format) ·
[Add a Language](#-plugging-in-a-new-language) ·
[Contributing](#-contributing)

</div>

---

## 🎯 Why tonelayer?

Building a high-quality **Text-to-Speech (TTS)** dataset for a tonal language (such as **Fongbe**) hits a recurring bottleneck: raw human and ASR transcriptions routinely mix **conflicting orthographic conventions** (e.g. grave-marked low tones vs. unmarked low tones), **omitted diacritics**, and **ambiguous tonal minimal pairs** (`ɖo` / `ɖó`, `yi` / `yí`, `xwe` / `xwé`, `tɔn` / `tɔ́n`).

| Approach | Unmarked vowels (~50% of text) | Minimal pairs | Audio verification | TTS Dataset QA |
|---|---|---|---|---|
| **Naive diacritic reader** | Blindly labeled `L` (corrupts training data) | Ignored | None | None |
| **`tonelayer`** | Confirmed via lexicon/context/F0, or explicitly marked `unresolved` (`?`) | Disambiguated by syntactic context rules | Optional speaker-normalized F0 (semitones) | Per-utterance `tts_qa` score, OOV list & conflict flags |

> [!IMPORTANT]
> **`tonelayer` never guesses.** An unmarked vowel outside the lexicon and context rules is reported as `"tone": null`, `"source": "unresolved"` with explicit candidate tones — so noisy labels never silently enter your TTS training split.

---

## 🏗 Architecture

```mermaid
flowchart LR
    A["Raw Transcription<br/>(.txt / .tsv / CLI)"] --> B["Layer 1: Graphic<br/>Unicode NFD/NFC &<br/>Syllabifier"]
    B --> C["Layer 2: Language Adapter<br/>Unambiguous Lexicon +<br/>Context Rules + Phonology"]
    C --> D["Layer 3: Acoustic F0<br/>(Optional)<br/>Semitone Pitch & Slope"]
    E["Audio + Alignments<br/>(WhisperX / MFA)"] -.-> D
    D --> F["Structured JSON / JSONL<br/>+ Normalized Text<br/>+ TTS QA Report"]
```

- **Layer 1 — Graphic**: NFD/NFC diacritic parsing (`H`, `L`, `LH`, `HL`, `M`), stray-whitespace cleanup (`bɛ ́` → `bɛ́`), language-specific syllabification, and depressor-consonant flagging (`depressor: true/false`).
- **Layer 2 — Linguistic (`LanguageAdapter`)**: unambiguous lexicon lookup (extensible via `--lexicon`), productive morphology, contextual disambiguation for tonal minimal pairs/triplets, and orthographic convention detection.
- **Layer 3 — Acoustic F0 *(optional)***: speaker-normalized semitone F0 measurement via `praat-parselmouth` or `librosa` to resolve OOV syllables and catch audio/text contradictions before training.

---

## 🌍 Supported Languages

| ISO 639-3 | Language | Aliases | Lexicon & Rules | References |
|---|---|---|---|---|
| `fon` | **Fongbe (Fon)** | `fongbe`, `fongbè`, `fɔngbe` | ~520 unambiguous entries, `-gɔ́` ordinals, 65 contextual pairs/triplets, depressor consonants, F0 surface tolerances | [resources/fon/REFERENCES.md](resources/fon/REFERENCES.md) |

> [!TIP]
> Want to plug in **Yoruba (`yor`)**, **Ewe (`ewe`)**, **Gungbe (`guw`)**, **Igbo (`ibo`)**, or another tonal language? See the 60-line working Yoruba example in [examples/custom_adapter_example.py](examples/custom_adapter_example.py).

---

## ⚡ Quick Start

### Installation

```bash
# Core text engine (Python 3.10+, zero external dependencies)
pip install -e .

# Optional: acoustic F0 layer with Praat / Parselmouth (recommended)
pip install -e ".[audio]"

# Optional: acoustic F0 layer with librosa
pip install -e ".[audio-librosa]"
```

### CLI

```bash
# 1. List available language adapters
tonelayer --list-langs

# 2. Annotate a Fongbe sentence (restores omitted accents automatically)
tonelayer --lang fon "Mɛjitɔ azɔmɛvi lɛ tɔn kplé ɖo sibigbe"

# 3. Audit a TSV dataset and print a TTS QA summary report
tonelayer --lang fon -i examples/sample_fon.tsv -o output.json --report

# 4. Export JSON Lines for large TTS pipelines + custom lexicon
tonelayer --lang fon -i dataset.tsv --col text --lexicon extra.tsv --jsonl -o tones.jsonl --report

# 5. Cross-check with audio F0 (WhisperX / MFA word timestamps)
tonelayer --lang fon "axɔ́sú ɔ́ wá" --audio sample.wav --alignments align.json
```

### Python API

```python
from tonelayer import ToneAnnotator

annotator = ToneAnnotator(lang="fon")
result = annotator.annotate("Mɛjitɔ azɔmɛvi lɛ tɔn kplé ɖo sibigbe")

print(result.normalized_text)
# Mɛjitɔ́ azɔ̌mɛví lɛ́ tɔn kplé ɖo síbígbe

print(result.global_profile)
# L-L-H L-LH-L-H H L H L H-H-L

print(result.tts_qa.tts_ready, result.tts_qa.resolution_rate)
# True 1.0
```

---

## 📦 Output Format

<details>
<summary><strong>Click to view full JSON output &amp; TTS QA report example</strong></summary>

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

Subclass `tonelayer.LanguageAdapter` and register it either **in Python** or as an **installable pip plugin**:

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

Or expose it from a standalone package via Python entry points:

```toml
[project.entry-points."tonelayer.adapters"]
yor = "tonelayer_yoruba:YorubaAdapter"
```

---

## 🤝 Contributing

Developers, linguists, researchers, and native speakers are all welcome. Pick one of the **3 contribution tracks** using our [GitHub Issue Templates](https://github.com/ahouetonde/tonelayer/issues/new/choose):

| Track | What to contribute | Where it lives |
|---|---|---|
| **1. Fix an existing rule** | Report a wrong tone, false conflict, ambiguous minimal pair, or refine a syllabification/context rule | `src/tonelayer/adapters/<lang>/` & `tests/` |
| **2. Provide an academic / official reference** | Share papers, grammars, dictionaries, official standards, or open-access PDFs backing up a rule | `resources/<lang>/REFERENCES.md` & `resources/<lang>/` |
| **3. Propose a new language** | Submit a language spec (tone inventory, minimal pairs, sources) or implement a `LanguageAdapter` | `src/tonelayer/adapters/<lang>/` |

Read [CONTRIBUTING.md](CONTRIBUTING.md) and [resources/README.md](resources/README.md) for guidelines.

---

## 🗂 Repository Layout

<details>
<summary><strong>Click to view directory tree</strong></summary>

```text
tonelayer/
├── .github/
│   ├── ISSUE_TEMPLATE/         # 3 structured contribution forms (rules, references, new languages)
│   ├── workflows/ci.yml        # GitHub Actions CI (Python 3.10 – 3.13)
│   └── PULL_REQUEST_TEMPLATE.md
├── src/tonelayer/
│   ├── models.py               # Typed dataclasses (Syllable, Word, Utterance, TTS QA)
│   ├── io_utils.py             # .txt/.tsv reader, JSON/JSONL writer, QA report
│   ├── cli.py                  # `tonelayer` CLI
│   ├── core/
│   │   ├── unicode_tones.py    # NFD/NFC normalization & combining tone marks
│   │   ├── audio_f0.py         # Speaker-normalized semitone F0 analyzer
│   │   └── pipeline.py         # Language-agnostic multi-layer orchestrator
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
