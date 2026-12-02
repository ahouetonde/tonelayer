# tonelayer

Text in, tones out. In between, the rules of the language and nothing else.

```bash
$ tonelayer "Mɛjitɔ́ azɔ̌mɛví lɛ́ tɔn kplé ɖo síbígbe"
L-L-H L-LH-L-H H L H L H-H-L
```

`tonelayer` reads a text written in a tonal language and returns the tone of each syllable. It
does this with rules: how a word is cut into syllables, which tone each accent writes, which tone
a vowel without accent carries. It contains no word list. The same text always gives the same
tones, and every tone can be traced to the rule that produced it.

Fongbe (`fon`) is the first language. Others plug in as adapters.

## Install

Python 3.10 or later, no dependency.

```bash
pip install -e .
```

## Use

```bash
tonelayer "azɔ̌ ɖé"                      # L-LH H
tonelayer --json "azɔ̌ ɖé"               # syllables, tones, and the rule behind each tone
tonelayer -i sentences.tsv -o tones.tsv  # one line per text: id, tab, tones
tonelayer --rules                        # the rules of the language, with their references
tonelayer --surface "hwevísatɔ́"         # pronounced tones instead of written tones
```

```python
from tonelayer import tones, ToneAnnotator

tones("Mɛjitɔ́ azɔ̌mɛví lɛ́ tɔn")        # 'L-L-H L-LH-L-H H L'

result = ToneAnnotator("fon").annotate("azɔ̌ ɖé")
for word in result.words:
    for s in word.syllables:
        print(s.syllable, s.tone, s.rules)
# a   L   ['FON-T6']
# zɔ̌  LH  ['FON-T3']
# ɖé  H   ['FON-T1']
```

Syllables of a word are joined by `-`, words are separated by a space.

| Code | Tone |
|---|---|
| `H` | high |
| `L` | low |
| `LH` | rising |
| `HL` | falling |
| `M` | mid |
| `!H` | high, lowered by one step (downstep), pronounced tones only |
| `?` | the orthography of the language does not say (never happens in Fongbe) |

## The rules for Fongbe

`tonelayer --rules` prints this list. The code is in `src/tonelayer/adapters/fon/`.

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

```bash
$ tonelayer "hwevísatɔ́"
L-H-L-H
$ tonelayer --surface "hwevísatɔ́"
L-H-H-!H
```

## What the tool does not do

It does not restore missing accents. `Mɛjitɔ azɔmɛvi`, typed without accents, is read as written:
all low. In Fongbe the tone belongs to the word (`xwe` and `xwé` are two words), so no rule can
find it from the letters alone. That job needs a dictionary, and a dictionary is a different tool.

It does not know which words are foreign. A French or English word in a Fongbe sentence is cut
and read like any other word. Remove such words first if the tones matter.

The pronounced tones are experimental. The three rules applied come from the description of
Fongbe phonology by Lefebvre and Brousseau, as summarised in secondary sources, and have not
been checked against recordings. They are applied inside a word only. Two further rules of the
grammar are left out on purpose:

- A high tone is pronounced rising after a voiced consonant. The orthography already writes
  this rising tone with a caron (`mǐ`, `nǔ`, `azɔ̌`), so applying the rule to every acute accent
  would contradict the text.
- In a phrase, a high tone lasts until the last syllable, and a final low tone becomes falling.
  The limits of these phrases depend on syntax and cannot be read from the spelling.

## Adding a language

An adapter is a class that states the rules of one language. The minimum is the syllable cut;
the accents and the tone of an unmarked vowel are declared as data.

```python
from tonelayer import GraphicSyllable, LanguageAdapter, Rule, register_adapter

@register_adapter
class YorubaAdapter(LanguageAdapter):
    lang_code = "yor"
    lang_name = "Yorùbá"
    tone_names = {"H": "high", "M": "mid", "L": "low"}
    mark_rules = {"H": "YOR-T1", "L": "YOR-T2"}
    unmarked_tone = "M"          # leave None if the orthography does not settle it
    unmarked_rule = "YOR-T3"
    rules = (Rule("YOR-T1", "tone", "An acute accent writes a high tone.", "reference"), ...)

    def syllabify(self, word: str) -> list[GraphicSyllable]:
        ...
```

A working example is in `examples/custom_adapter_example.py`. An adapter can also be published
as a separate package through the `tonelayer.adapters` entry point. See
[CONTRIBUTING.md](CONTRIBUTING.md).

## Tests

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

## Licence

MIT. See [LICENSE](LICENSE).
