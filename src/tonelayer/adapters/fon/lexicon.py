"""Unambiguous Fongbe tonal lexicon (DGLN / CENALA practical orthography).

Contains ~520 unambiguous entries (fixed grammatical morphemes, numerals 1-100,
productive -gɔ́ ordinals, and verified core vocabulary).
Tonal minimal pairs and triplets (e.g. ɖo/ɖó, nɔ/nɔ́, nukún/nǔkún, yi/yí, wa/wá,
xwédo/xwedó) are intentionally excluded and handled in context_rules.py.
"""

from __future__ import annotations

import unicodedata

from tonelayer.core.unicode_tones import strip_combining_marks


def strip_fon_tones(word: str) -> str:
    """Strip combining tone marks and normalize Fongbe orthographic variants."""
    base = strip_combining_marks(word)
    # Capital Eth 'Ð' (U+00D0), commonly used as uppercase 'ɖ', lowercases to 'ð'
    return base.replace("ε", "ɛ").replace("ð", "ɖ")


FIXED_GRAMMAR_WORDS: tuple[str, ...] = (
    # Fixed particles and determiners
    "ɔ́", "wɛ", "ó", "élɔ́", "énɛ́", "ɖíe", "ka", "bǐ", "ɖěbǔ", "ɖěvo",
    "ɖésú", "ɖésúnɔ", "jɛ́n", "tlɛ", "káká",
    # Unambiguous pronouns and possessives
    "un", "yě", "nyɛ", "hwi", "ɛ", "i", "émí", "yěɖée", "hwiɖée", "nyɛɖésú",
    "éɖésúnɔ", "mɛɖésúnɔ", "mɛɖěbǔ", "mɛɖé",
    "ce", "towe", "yětɔn", "émítɔn",
    # Unambiguous TAM markers, conjunctions, prepositions, interrogatives
    "ná", "ɖɔ", "bɔ", "có", "cóbó", "cóbɔ", "cóbónú", "bónú", "ényí", "amɔ̌",
    "alǒ", "kabǐ", "kpódó", "lobo", "wútú", "ɖɔhun", "fítɛ́", "étɛ́wú",
    "nabí", "ɖětɛ́", "gbɔn", "nǔtí", "mɛtí", "sɔgúdo", "hwenɛnu", "gúdo",
    "kɔn", "lɔ",
    # Fixed elisions
    "ɖ'é", "ɖ'ayǐ", "n'i", "d'alɔ",
)

FIXED_NUMERALS: tuple[str, ...] = (
    "yǎyá", "ɖokpó", "atɔn", "ɛnɛ", "atɔ́ɔ́n", "ayizɛ́n", "tɛ́nwe",
    "tántɔn", "tɛ́nnɛ", "wǒ", "wǎtɔn", "wɛ̌nɛ", "afɔtɔn",
    "gban", "kanɖé", "kanwe", "kanweko", "afɔwó", "nukɔntɔn", "adaɖé",
)

ORDINAL_BASES: dict[str, str] = {
    "we": "we",
    "atɔn": "atɔn",
    "ɛnɛ": "ɛnɛ",
    "atɔɔn": "atɔ́ɔ́n",
    "ayizɛn": "ayizɛ́n",
    "tɛnwe": "tɛ́nwe",
    "tantɔn": "tántɔn",
    "tɛnnɛ": "tɛ́nnɛ",
    "wo": "wǒ",
    "wewe": "wěwe",
    "watɔn": "wǎtɔn",
    "wɛnɛ": "wɛ̌nɛ",
    "afɔtɔn": "afɔtɔn",
    "ko": "ko",
    "gban": "gban",
    "kanɖe": "kanɖé",
    "kanwe": "kanwe",
    "kanweko": "kanweko",
}

UNAMBIGUOUS_LEXICON_WORDS: tuple[str, ...] = (
    # People, family, and society
    "mɛjitɔ́", "nɔví", "xɔ́ntɔn", "hɛ̌nnu", "hɛ̌nnumɔ", "hɛ̌nnumɛ", "hɛ̌nnumɛnu",
    "hwɛndo", "súnnu", "nyɔ̌nu", "súnnuví", "nyɔ̌nuví", "yɔkpɔ́vú",
    "vǐ", "vǐyɛ̌yɛ́", "yɛ̌yɛ́", "dɔ̌nkpɛ́vú", "ɖyɔ̌vǐ", "nyaví", "mɛxó",
    "mɛɖaxó", "daagbó", "dadá", "fofó", "nylɔ", "nylɔylɔ́ví", "ataví",
    "atavíylɔ́ví", "asú", "gbɛtɔ́", "toví", "jǒnɔ", "yovó", "mɛwi",
    "axɔ́sú", "togán", "tokpɔnlagán", "kɔ́mɛgán", "gletoxogán", "ɖɛ̌mɛnu",
    "kponɔ", "mɛ̌si", "dotóo", "azɔ̌mɛví", "wěmaxɔmɛví", "kplɔ́nyijǐalavɔví",
    "dǎwe", "nǎwe", "nɔzo", "tánti",
    # Occupations and agent nouns
    "azɔ̌watɔ́", "nǔsatɔ́", "nǔxɔtɔ́", "axisinɔ", "ajɔ̌tɔ́", "ajɔ̌watɔ́",
    "glesi", "hwevíwlítɔ́", "lansatɔ́", "mǎnɔ", "atásatɔ́", "kisatɔ́",
    "dokɔ́satɔ́", "mɔ̌tokuntɔ́", "hǔnkuntɔ́", "zokɛkɛ́kúntɔ́", "zěmijannɔ",
    "tɔjíhúnkuntɔ́", "atínkpatɔ́", "xwlɛkpatɔ́", "agbɛdɛ́", "alɔnuzɔ́watɔ́",
    "kɛkɛ́blóɖótɔ́", "vǐjímɛtɔ́", "amasinkwínsatɔ́", "azinzɔnnɔ",
    "wěgbójínɔtɔ́", "nǔkplɔ́nmɛtɔ́", "atínsínsɛ́nsatɔ́",
    # Places, buildings, and geography
    "xwégbe", "toxo", "gletoxo", "tokpɔnla", "yovótomɛ", "dotóxwé",
    "azɔ̌mɛxwé", "azɔ̌mɛ", "wěmaxɔmɛ", "wěxɔmɛ", "kplɔ́nyijǐalavɔ",
    "azɔ̌xwé", "azɔ̌xɔsá", "axɔ́súxwé", "hwɛɖɔxɔsá", "akwɛ́sɛ́xwétɛn",
    "sinsɛnxɔ", "sinsɛn", "nǔsatɛn", "ajɔ̌xɔ", "ahansaxwé", "amǐsaxwé",
    "cɔ́fu", "axi", "aximɛ", "ximɛ", "ali", "alitó", "alixo", "alikpléhɔ̌nkántɛn",
    "hǔndótɛn", "aklódótɛn", "kɔ́xota", "glemɛ", "dogbó", "nɔtɛn", "tɛn",
    "ayǐkúngban", "fínɛ́", "linsinmɛ", "jɛnukɔn", "nukɔn", "tɛ́ntin",
    "tomɛ", "tomɛfí", "wimɛ", "numɛ", "dómɛ", "zunkanmɛ", "aɖisíxwé",
    # Common Beninese and regional toponyms
    "kútɔ́nu", "agbǒmɛ", "xɔgbónu", "glexwé", "gbɔxikɔn", "akpákpá",
    "alada", "godomɛ", "sɛmɛ", "lɔkɔsá", "kɔvɛ́", "lomɛ",
    "awɔnlin", "hilakɔ́njí", "misɛbɔ", "kalaví",
    # Body and health
    "agbaza", "alɔ", "afɔ", "awɔntín", "abɔ̌ta", "aɖǔ", "xomɛ", "lanmɛ",
    "zozo", "avívɔ", "azɔn", "zǎnsúkpɛ́zɔn", "hwesivɔ́zɔn", "mǐsláslá",
    "xomɛwlíwlí", "nǔnywɛ́", "amasin", "atínkɛn", "amasinkwín", "gběmasin",
    "abǎhwɛn", "hunyijǐhunwádo", "hunɖiɖa", "amlɔ", "afɔkpo", "adɔ",
    "lanmɛkpɔ́nnúmɛ",
    # Food, animals, and nature
    "nǔɖuɖu", "núsúnnú", "wɔ̌", "amiwɔ", "wɔ̌xúxú", "mɔ̌likún", "gbadé",
    "timáti", "takín", "ayoma", "teví", "kókó", "bɔbɔ", "hweví", "kokló",
    "koklólan", "gbɔ̌lan", "nyibú", "nyibúlan", "ahan", "amǐ", "súkle",
    "atín", "atínsínsɛ́n", "ama", "mángatín", "jinukún", "zǎnsúkpɛ́",
    "hwesivɔ́", "jɔhɔn", "sunví", "myɔ", "babá", "tɔsisa", "xu", "degɔn",
    "azǐmi",
    # Objects, transport, documents, and currency
    "wěma", "jijiwéma", "kúnnuɖewéma", "mɛɖedógesíwéma", "tomɛyiyiwéma",
    "azɔ̌wéma", "lɛ̌nyíwéma", "hǔnkunkunwéma", "wěgbó", "wěkwín", "akwɛ́",
    "caki", "kpɔ́nwun", "cɛ́nji", "axɔ́", "alǒkan", "alǒkankɛ́n",
    "gbǎvíbówúnbówún", "gbǎvínǔkpɔ́nnu", "zogbɛ́n", "mɔ̌to", "kɛkɛ́",
    "zokɛkɛ́", "zěmijan", "jɔmɛhún", "tɔjíhún", "akló", "agban",
    "tɛ́nkpɔ́n", "gbǎví", "távo", "azinkpo", "gannú", "awǎjijɛ",
    "alitawóvi", "avɔ", "awu", "gbǎkún", "aɖǐ", "asyá", "azɔ̌wanú",
    "bɔ̌lu", "káti", "acɛ", "anɔ̌núgbe", "glɛnsíngbe", "flanségbe",
    "fɔngbe", "sinmɛ", "wǎn", "wezun",
    # Time, days, months, and events
    "hwenu", "hwe", "sun", "azǎn", "égbe", "ayǐhɔ́ngbe", "zǎnzǎn", "hwemɛ", "gbadanu",
    "zǎnmɛ", "kéze", "ganxixo", "cɛ́jú", "aklúnɔzángbla", "sɛgbla",
    "tɛnígbe", "táatagbe", "azǎngagbe", "nyɔnuzángbe", "axɔ́súzángbe",
    "síbígbe", "aklúnɔzángbe", "alǔunsun", "zofínkplɔ́sun", "avivɔsun",
    "woosun", "xwejísun", "gbɔjɛ", "jijizán", "jijizánxwé", "alɔwlíwlí",
    "sɔ́misɔ́mi", "nǔwiwa", "vodúnxwe", "vǐɖetɔ́n", "sunzán", "fífó",
    "vivɔnu", "bǐbɛ́mɛ", "gblamɛ", "hwelɛ́kɔ",
    # Unambiguous verbs, verbal nouns, and core concepts
    "bló", "tunwun", "kanbyɔ́", "sɛ́dó", "lɛ́kɔ", "jínjɔ́n", "nɔte",
    "kplɔ́n", "kplɔ́nkplɔ́n", "kplá", "kplé", "kplékplé", "flín", "wɔn",
    "kpéwú", "gbéjé", "ɖótó", "jɛte", "cíte", "fɔ́n",
    "wlán", "klɔ́", "húzú", "lílɛ́", "ɖyɔ́", "gosín", "bɛ́sín", "tínmɛ",
    "xlɛ́", "ylɔ́", "hɛn", "byɔ́", "azɔ̌", "azɔ̌wiwa", "sɔgbe", "vɛ́wǔ",
    "gblé", "jlá", "cyɔ́n", "sixú", "xɔ", "kpɔ́n", "ja", "zé", "bɛ́",
    "te", "kú", "ɖi", "nyɔ́", "jó", "wlí", "dɔ́", "tɛnmɛ", "vɛ́", "bú",
    "gɔ́", "gbɛ̌ta", "awǎ", "wǔvɛ́", "nukúnɖíɖó", "xɔgbígbá", "ayihúndida",
    "ayihún", "wáyi", "klɛ́", "zɔnlin", "hlɔ̌nhlɔ́n", "hwedó", "tuto",
    "tito", "dɔkun", "bǔninɔ", "ɖiɖódonu", "kpɛ́nkpɛ́n", "súsú", "fífá",
    "ɖuɖu", "yiyi", "xixa", "ɖiɖɔ", "jijɛ", "jija", "bibyɔ́", "bibɛ",
    "xíxlɛ́", "kikanbyɔ́", "fínfɛ́n", "tíntɔ́n", "ɖiɖetɔ́n", "gbigbɔn",
    "ɖa", "ɖiɖa", "se", "gbló", "ada",
    # Adjectives, adverbs, and misc
    "ɖagbe", "ɖaxó", "kpɛví", "yɔ̌yɔ́", "xóxó", "vɔvɔ", "wiwi",
    "syɛ́nsyɛ́n", "víví", "kléwún", "tawun", "ganjí", "tlóló", "bléwún",
    "hwɛhwɛ", "tɛgbɛ", "hwebǐnu", "gbeɖé", "kpɛɖé", "gěgé", "sukpɔ́",
    "kpowun", "dandan", "kɛnklɛ́n", "pɛ́pɛ́", "pɛ́pɛ́pɛ́", "xwíí", "vo",
    "vǔ", "tají", "ɖiga", "xúxú", "blíblí", "nyanya", "nuvo",
    "hunhun", "hǎgbɛ́", "kɛ́ɖɛ́", "tlɔlɔ", "tlala", "éo", "ɛɛn", "wǐnnyáwínnyá",
    "gbɔjɛzán", "agbahwlɛnhwlɛntɛn", "akwɛ́zínzán", "akwɛ́kplékplé",
    "nǔkanbyɔ́", "xɔgbígbázɔ̌", "acɛkpikpa", "mɛɖésúsínínɔzán", "wěɖexámɛ",
)


def build_default_lexicon() -> dict[str, str]:
    """Build the {tone_stripped_key: canonical_dgln_form} lookup dictionary."""
    lexicon: dict[str, str] = {}
    for group in (FIXED_GRAMMAR_WORDS, FIXED_NUMERALS, UNAMBIGUOUS_LEXICON_WORDS):
        for word in group:
            canonical = unicodedata.normalize("NFC", word.lower())
            key = strip_fon_tones(canonical)
            if key in lexicon and lexicon[key] != canonical:
                raise ValueError(
                    f"Duplicate key collision in unambiguous lexicon for '{key}': "
                    f"{lexicon[key]} vs {canonical}"
                )
            lexicon[key] = canonical
    return lexicon


def lookup_fon_lexicon(word: str, lexicon: dict[str, str]) -> str | None:
    """Look up a word in the unambiguous lexicon or resolve a productive -gɔ́ ordinal."""
    key = strip_fon_tones(word)
    if key in lexicon:
        return lexicon[key]

    if key.endswith("gɔ") and len(key) > 2:
        base = key[:-2]
        if base in ORDINAL_BASES:
            return ORDINAL_BASES[base] + "gɔ́"

    return None
