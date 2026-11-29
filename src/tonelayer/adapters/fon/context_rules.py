"""Contextual disambiguation rules for 65 Fongbe tonal minimal pairs and triplets.

Each rule fires only when a reliable syntactic or collocational cue is present;
otherwise it returns None to avoid introducing noisy labels into a TTS dataset.
"""

from __future__ import annotations

from tonelayer.models import ContextResolution

AMBIGUOUS_FORMS: dict[str, tuple[str, ...]] = {
    "ɖo": ("ɖo", "ɖó"),
    "do": ("do", "dó"),
    "nɔ": ("nɔ", "nɔ́"),
    "bo": ("bo", "bó"),
    "e": ("e", "è", "é"),
    "a": ("a", "à", "ǎ"),
    "mi": ("mi", "mì", "mǐ"),
    "mitɔn": ("mitɔn", "mǐtɔn"),
    "nu": ("nu", "nú", "nǔ"),
    "ɖe": ("ɖe", "ɖé", "ɖě"),
    "yi": ("yi", "yí"),
    "wa": ("wa", "wá"),
    "sɔ": ("sɔ", "sɔ́"),
    "tɔn": ("tɔn", "tɔ́n"),
    "tɔ": ("tɔ", "tɔ́"),
    "to": ("to", "tó"),
    "xwe": ("xwe", "xwé"),
    "ko": ("ko", "kó"),
    "gbe": ("gbe", "gbé"),
    "gbɛ": ("gbɛ", "gbɛ́", "gbɛ̌"),
    "ma": ("ma", "má", "mǎ"),
    "sin": ("sin", "sín"),
    "sa": ("sa", "sá"),
    "su": ("su", "sú"),
    "ta": ("ta", "tá"),
    "mɛ": ("mɛ", "mɛ́"),
    "vɔ": ("vɔ", "vɔ́"),
    "wu": ("wú", "wǔ"),
    "fi": ("fí", "fi"),
    "hun": ("hun", "hǔn"),
    "kan": ("kan", "kán"),
    "kpa": ("kpá", "kpa"),
    "kpo": ("kpó", "kpo"),
    "gbɔ": ("gbɔ", "gbɔ̌"),
    "ni": ("ní", "n'i"),
    "si": ("si", "sí"),
    "kɔ": ("kɔ", "kɔ́"),
    "jɛ": ("jɛ", "jɛ́"),
    "lɛ": ("lɛ", "lɛ́"),
    "ji": ("ji", "jí", "jǐ"),
    "nukun": ("nukún", "nǔkún"),
    "gan": ("gan", "gǎn"),
    "nyi": ("nyí", "nyi"),
    "ɖu": ("ɖu", "ɖú"),
    "xo": ("xo", "xó"),
    "xa": ("xa", "xá"),
    "zan": ("zan", "zán", "zǎn"),
    "jlo": ("jló", "jlǒ"),
    "nɛ": ("nɛ́", "nɛ̌"),
    "gɔn": ("gɔn", "gɔ́n"),
    "kun": ("kun", "kún"),
    "we": ("we", "wě"),
    "ayi": ("ayi", "ayǐ"),
    "din": ("din", "dín"),
    "ba": ("ba", "bǎ"),
    "mɔ": ("mɔ", "mɔ̌"),
    "akpa": ("akpa", "akpá"),
    "hɔn": ("hɔn", "hɔ́n"),
    "sɛ": ("sɛ", "sɛ́"),
    "hwɛ": ("hwɛ", "hwɛ̌"),
    "tɛ": ("tɛ", "tɛ́"),
    "xwedo": ("xwédo", "xwedó"),
    "dasa": ("dasa", "dǎsa"),
    "wewe": ("wěwe", "wěwé"),
    "asi": ("asi", "así"),
    "zɔ": ("zɔ", "zɔ́"),
}

SUBJECT_PRONOUNS = frozenset({"un", "a", "e", "mi", "ye", "emi", "nyɛ", "hwi"})
TAM_MARKERS = frozenset({
    "na", "nɔ", "ko", "ɖo", "ni", "ka", "sɔ", "lɛ", "ma", "sixu", "si", "kun", "ja", "vɔ",
})
CONJUNCTIONS = frozenset({
    "bɔ", "bo", "ɖɔ", "bonu", "cobo", "cobɔ", "cobonu", "enyi", "amɔ", "alɔ",
    "kabi", "lobo", "hun", "nu",
})
POSSESSIVES = frozenset({"ce", "towe", "tɔn", "mitɔn", "yetɔn", "emitɔn"})
NUMERAL_WORDS = frozenset({
    "ɖokpo", "we", "atɔn", "ɛnɛ", "atɔɔn", "ayizɛn", "tɛnwe", "tantɔn",
    "tɛnnɛ", "wo", "wewe", "watɔn", "wɛnɛ", "afɔtɔn", "ko", "gban",
    "kanɖe", "kanwe", "kanweko", "afɔwo", "afɔ", "nabi",
})
COMMON_VERBS = frozenset({
    "wa", "yi", "blo", "ɖu", "xɔ", "sa", "mɔ", "ze", "jo", "fɔn", "kplɔn",
    "kpla", "kple", "sɛ", "sɛdo", "bɛ", "wlán", "wlan", "xa", "klɔ", "nu",
    "ɖa", "ɖe", "ɖɔ", "gbɛ", "gba", "gbɔ", "hun", "su", "tɔn", "lɛkɔ",
    "jɛ", "jɛte", "cite", "nɔte", "jinjɔn", "wli", "dɔ", "flin", "wɔn",
    "kpewu", "gbeje", "xwedo", "ɖoto", "dasa", "huzu", "lilɛ", "ɖyɔ",
    "gosin", "bɛsin", "tinmɛ", "xlɛ", "ylɔ", "hɛn", "byɔ", "jla", "cyɔn",
    "sixu", "nyi", "xo", "da", "vɛ", "ku", "kun", "si", "ba", "sin", "kpɔn",
    "tɛ", "ta", "gble", "vɔ", "lɛ", "ja", "kɔn", "dɔn", "hu", "ji", "mlɔ",
})
PLACES_AND_DIRS = frozenset({
    "dotɔxwe", "dotoxwe", "xwegbe", "glemɛ", "aximɛ", "toxo", "gletoxo",
    "finɛ", "fi", "xɔ", "xwe", "azɔmɛ", "azɔmɛxwe", "wemaxɔmɛ", "wexɔmɛ",
    "kplɔnyijialavɔ", "hwɛɖɔxɔsa", "akwɛsɛxwetɛn", "sinsɛnxɔ", "nusatɛn",
    "kutɔnu", "parakou", "dakar", "abidjan", "lomɛ", "alada", "agbɔmɛ",
    "xɔgbonu", "glexwe", "gbɔxikɔn", "akpakpa", "godomɛ", "sɛmɛ", "djougou",
    "natitingou", "ketou", "glazoue", "tomɛ", "yovotomɛ", "ji", "xu", "tɔ",
    "kpɔn", "kanbyɔ", "ba", "yi", "ɖo", "te", "gɔn",
})
DRINKS_AND_MEDS = frozenset({
    "sin", "ahan", "amasin", "atinkɛn", "amasinkwin", "gbɛmasin", "quinine",
    "para", "koko", "dotɔmɛsin",
})
DAYS_AND_TIME = frozenset({
    "zanzan", "gbadanu", "zanmɛ", "hwemɛ", "egbe", "sɔ", "hwenu", "azan",
    "xwe", "sun", "aklunɔzangbla", "sɛgbla", "tenigbe", "taatagbe", "azangagbe",
    "nyɔnuzangbe", "axɔsuzangbe", "sibigbe", "aklunɔzangbe", "gan", "ganxixo",
    "cɛju", "keze", "din", "hwenɛnu",
})


def _tok(bases: list[str], idx: int) -> str | None:
    if 0 <= idx < len(bases):
        return bases[idx]
    return None


def _has_in_window(bases: list[str], start: int, end: int, target: str | frozenset[str]) -> bool:
    lo = max(0, start)
    hi = min(len(bases), end)
    if isinstance(target, str):
        return any(bases[k] == target for k in range(lo, hi))
    return any(bases[k] in target for k in range(lo, hi))


def resolve_ambiguous_word(
    raw_tokens: list[str],
    bases: list[str],
    idx: int,
    *,
    has_question_mark: bool = False,
) -> ContextResolution | None:
    """Disambiguate the token at index idx using surrounding context, or return None."""
    base = bases[idx]
    if base not in AMBIGUOUS_FORMS:
        return None

    prev1 = _tok(bases, idx - 1)
    prev2 = _tok(bases, idx - 2)
    next1 = _tok(bases, idx + 1)
    next2 = _tok(bases, idx + 2)
    n = len(bases)

    # --- 1. ɖo / ɖó ---
    if base == "ɖo":
        if next1 == "wɛ":
            return ContextResolution("ɖó", "ɖó_main_verb_before_wɛ")
        if next1 == "na":
            if _has_in_window(bases, idx + 2, idx + 6, "wɛ"):
                return ContextResolution("ɖo", "ɖo_prospective_progressive")
            return ContextResolution("ɖó", "ɖó_obligation_na")
        if next1 in ("kpɔ", "xa"):
            return ContextResolution("ɖó", "ɖó_collocation_kpɔ_xa")
        if _has_in_window(bases, idx + 1, idx + 10, "wutu"):
            return ContextResolution("ɖó", "ɖó_causal_wútú")
        if _has_in_window(bases, idx + 1, idx + 8, "wɛ") and not _has_in_window(bases, idx - 4, idx, "ɖo"):
            return ContextResolution("ɖo", "ɖo_progressive_wɛ")
        if next1 in (
            "te", "to", "ta", "jlo", "ayi", "zozo", "hudo", "akwɛ", "caki",
            "nukun", "xwe", "vǐ", "vi", "azɔn", "jɔhɔn", "sinmɛ", "zogbɛn",
            "gbɔlan", "ayoma", "timati", "numɛro", "wɛkwin", "nyikɔ",
        ):
            if (
                next1 == "te"
                and prev1 in ("e", "ye", "mi", "un", "bɔ", "bo", "lobo")
                and next2 in ("finɛ", "nɔ", "kpɔn", "bo")
            ):
                return ContextResolution("ɖo", "ɖo_te_standing")
            return ContextResolution("ɖó", "ɖó_have_locution")
        if (
            next1 in PLACES_AND_DIRS
            or next1 in DAYS_AND_TIME
            or next1 in (
                "ali", "axi", "cɔfu", "tavo", "kɔ", "kɔxota", "xomɛ", "lanmɛ",
                "tɔ", "xu", "banki", "otɛli", "parc", "alɔkan", "gbavibowunbowun",
                "televiziɔn", "ɛntɛnɛti", "kplɛkplɛ", "kplekple", "tɛnkpɔn",
                "taji", "dandan", "vo", "zɔ", "ganji", "gbesisɔ", "nukɔn",
                "akpa", "asi",
            )
        ):
            return ContextResolution("ɖo", "ɖo_locative_temporal_prep")
        if _has_in_window(bases, idx + 1, idx + 5, frozenset({"mɛ", "ji", "to", "kpa", "gɔn", "nu", "gudo"})):
            return ContextResolution("ɖo", "ɖo_prep_with_postposition")
        if prev1 in ("sɔ", "ma") and next1 not in PLACES_AND_DIRS and next1 not in DAYS_AND_TIME:
            return ContextResolution("ɖó", "ɖó_have_negation", confidence="medium")
        return None

    # --- 2. do / dó ---
    if base == "do":
        if prev1 in ("kun", "jɛ", "kunkun"):
            return ContextResolution("do", "do_noun_hole")
        if next1 in (
            "ku", "gbe", "nyikɔ", "awu", "avɔ", "jɔmɛhun", "zɛmijan", "wema",
            "wɛma", "kpa", "akpa", "aji", "tɛn", "te", "mɛ", "mi", "we", "e",
            "nu", "wu", "ji", "tɔ", "kpɔ", "hunhun", "nuvo", "banki", "agban",
            "gudo", "ajɔ", "kwɛ", "akwɛ",
        ):
            return ContextResolution("dó", "dó_verb_or_prep")
        if prev1 in (
            "sɛ", "ɖɔ", "xo", "xó", "jo", "sin", "gbɔ", "bɔ", "na", "nɔ",
            "ma", "ko", "e", "un", "a", "mi", "ye", "bo", "gan", "lɛ",
        ):
            return ContextResolution("dó", "dó_directional_verb")
        return None

    # --- 3. nɔ / nɔ́ ---
    if base == "nɔ":
        if next1 in POSSESSIVES or (prev1 == "sin" and next1 not in COMMON_VERBS):
            return ContextResolution("nɔ", "nɔ_noun_mother")
        if next1 in ("te", "fi", "finɛ", "zɔ", "gɔn", "dotoxwe", "dotɔxwe", "xwe", "xwegbe", "tɔ", "ganji") or prev1 == "nɔ":
            return ContextResolution("nɔ", "nɔ_verb_stay")
        if next1 in COMMON_VERBS or next1 in (
            "lɛ", "ya", "ɖo", "sɔ", "kplɔn", "ɖu", "sa", "wa", "yi", "ba",
            "kpɔn", "blo", "fɔn", "hun", "su", "nu", "klɔ", "tɛ", "da", "xo",
            "se", "jla", "vɛ", "gblé", "gble", "tɔn", "lɛkɔ",
        ):
            return ContextResolution("nɔ́", "nɔ́_habitual_marker")
        return None

    # --- 4. bo / bó ---
    if base == "bo":
        if next1 in ("na", "nɔ", "ɖo", "ma", "lɛ", "sɔ", "ka", "vɔ", "ya", "ko") or next1 in COMMON_VERBS:
            return ContextResolution("bó", "bó_same_subject_conj")
        if prev1 in ("blo", "sɔ") or next1 == "ɔ":
            return ContextResolution("bo", "bo_noun_charm", confidence="medium")
        return None

    # --- 5. e / è / é ---
    if base == "e":
        antecedents = (
            "mɛ", "fi", "nu", "hwenu", "wema", "wɛma", "azan", "xwe", "ali",
            "xɔ", "cɔfu", "mɔto", "vi", "vǐ", "hwevi", "amasin", "atinkɛn",
            "azɔ", "azɔxwe", "azɔwanu", "akwɛ", "nyikɔ", "agban", "sɛn", "sɔ",
            "aklunɔzangbla", "sɛgbla", "sun", "gbe", "tɛn", "nɔtɛn", "asya",
            "azinkpo", "alikplehɔnkantɛn", "atinkɛnxɔsa", "atinkɛnsisaxɔsa",
            "kplekple", "koklo", "koklolan", "nɔvi", "xɔntɔn", "gbɛtɔ",
            "dotoxwe", "axixwlɛxɔ",
        )
        if _has_in_window(bases, idx - 12, idx, "e") and (
            idx == n - 1 or next1 in ("ɔ", "mɛ", "wɛ", "a", "alɔ", "kabi", "bɔ", "bo", "kpo", "kpodo")
        ):
            if prev1 not in antecedents:
                return ContextResolution("é", "é_relative_clause_closer", confidence="medium")
        if prev1 in antecedents and idx < n - 1 and next1 not in ("ɔ", "bɔ", "bo", "amɔ", "kpo", "kpodo", "a"):
            return ContextResolution("e", "e_relative_marker")
        if (idx == 0 or prev1 in ("bɔ", "ɖɔ", "amɔ", "ɖo", "kabi", "alɔ", "hǔn", "hun", "cobo", "cobɔ")) and next1 in ("ɖesunɔ", "vivi", "nyɔ", "hwe", "ci", "gble", "kpo"):
            return ContextResolution("é", "é_3sg_stative_pronoun")
        return None

    # --- 6. a / à / ǎ ---
    if base == "a":
        if (
            idx == 0
            or prev1 in (
                "enyi", "nu", "bɔ", "ɖɔ", "amɔ", "alɔ", "kabi", "cobo", "cobɔ",
                "cobonu", "ɔ", "hun", "e", "zɛmijan", "zɛmijannɔ", "nawe",
                "dawe", "mɛɖaxo", "nɔ", "ce", "towe", "dǎwe", "nǎwe",
            )
        ) and next1 in (TAM_MARKERS | COMMON_VERBS):
            return ContextResolution("a", "a_2sg_subject_pronoun")
        if next1 in ("alɔ", "kabi", "ji"):
            if _has_in_window(bases, idx - 8, idx, frozenset({"ma", "sɔ", "gbeɖe", "ɖebu", "nuti", "mɛti", "kpewu"})):
                return ContextResolution("ǎ", "ǎ_negation_before_conj")
            return ContextResolution("à", "à_alternative_question")
        if idx == n - 1 or next1 in ("ɔ", "hun", "bɔ", "amɔ", "enɛ"):
            if has_question_mark and not _has_in_window(bases, idx - 8, idx, frozenset({"ma", "sɔ", "gbeɖe", "ɖebu"})):
                return ContextResolution("à", "à_final_question")
            if _has_in_window(bases, idx - 10, idx, frozenset({"ma", "sɔ", "gbeɖe", "ɖebu", "nuti", "mɛti", "kun"})):
                return ContextResolution("ǎ", "ǎ_final_negation")
        return None

    # --- 7. mi / mì / mǐ ---
    if base == "mi":
        if prev1 in ("flin", "byɔ", "sɔ", "kpla", "vɛ", "ɖu", "ɖuɖu", "finfɛn", "jlo", "ci", "flɛ", "jijo", "sin"):
            return ContextResolution("mì", "mì_1sg_object_pronoun")
        if (
            next1 == "kɛnklɛn"
            or prev1 == "kɛnklɛn"
            or (
                idx == 0
                and next1 in ("fɔn", "ku", "sixu", "yi", "wa", "na", "ɖo", "ma")
                and _has_in_window(bases, 0, n, frozenset({"nawe", "dawe", "mɛɖaxo", "towe"}))
            )
        ):
            return ContextResolution("mi", "mi_2pl_pronoun")
        return None

    # --- 8. nu / nú / nǔ ---
    if base == "nu":
        if (
            prev1 in ("hɔn", "xɔlihɛn", "hwesivɔ", "lampadaire", "sɔ", "tɔ", "ali", "zogbɛn", "xɔ", "toxo", "hwe", "bi", "ɔ")
            and next1 not in ("mi", "mì", "we", "ye", "e", "vi", "mɛ", "nɔ", "gletoxo")
        ):
            return ContextResolution("nu", "nu_postposition_edge")
        if next1 in DRINKS_AND_MEDS:
            return ContextResolution("nu", "nu_verb_drink")
        if (idx == 0 or prev1 in ("bɔ", "amɔ", "enɛ", "ɔ")) and _has_in_window(bases, idx + 1, idx + 10, "ɔ"):
            return ContextResolution("nú", "nú_conditional_conj")
        if next1 in (
            "mi", "we", "ye", "vi", "mɛ", "nɔ", "tɔ", "asi", "asu", "xɔntɔn",
            "nɔvi", "mɛxo", "mɛjitɔ", "gbɛtɔ", "axɔsu", "gan", "kɔmɛgan",
            "gletoxogan", "gletoxo", "azɔ", "azɔmɛvi", "jijizan", "jijizanxwe",
            "sɔ", "xwe", "aklunɔzangbla", "sɛgbla", "ganxixo", "tenigbe",
            "sibigbe", "caki", "francs", "ajɔ", "atinkɛn", "atin", "ama",
        ):
            return ContextResolution("nú", "nú_benefactive_prep")
        if (
            prev1 in ("ɖu", "kplɔn", "xa", "xɔ", "sa", "wa", "se", "kpɔn", "ba", "ɖa", "bló", "blo", "to", "sɔ", "ya", "wlan", "hɛn", "kɛ")
            or next1 in ("e", "ɖe", "ɖebu", "ɖevo", "elɔ", "enɛ", "bi", "kpɛɖe", "ti", "wiwa", "ɖuɖu")
        ):
            return ContextResolution("nǔ", "nǔ_noun_thing")
        return None

    # --- 9. ɖe / ɖé / ɖě ---
    if base == "ɖe":
        if next1 in ("vo", "bu", "tɛ"):
            return ContextResolution("ɖě", "ɖě_compound_pronoun")
        if next1 in ("wan", "aɖu", "akwɛ", "ayi", "axi", "xlɛ", "mi", "mɛ", "fli") or (
            prev1 in ("e", "ye", "mi", "un", "a", "na", "nɔ", "sixu", "ma")
            and (idx == n - 1 or next1 in ("e", "ɔ", "a", "gudo", "yi", "yite", "kpo", "ɖo"))
        ):
            return ContextResolution("ɖe", "ɖe_verb_exist_remove")
        if (
            prev1 in (
                "nu", "mɔto", "azɔn", "xɔ", "xwe", "xwé", "sun", "wema", "wɛma",
                "azɔ", "axi", "gbɛta", "nɔtɛn", "zozo", "koklo", "zokɛkɛ",
                "gbɛmasin", "banc", "tavo", "dɔkun", "dɔnkpɛvu", "ɖyɔvi",
                "kplɔn", "akwɛkplɛkplɛ", "dɔn", "atɔn", "we", "ɖokpo", "gojiblanu",
            )
            and next1 not in ("wayi", "ja", "sɔgbe")
        ):
            return ContextResolution("ɖé", "ɖé_indefinite_det")
        return None

    # --- 10. yi / yí ---
    if base == "yi":
        if next1 in (
            "gbe", "akwɛ", "kwɛ", "amasin", "jijiwema", "kunnuɖewema", "xɔ",
            "gbɔjɛ", "agban", "alɔtɛnu", "mɛ", "i", "e", "bacu", "baku",
            "wuvɛ", "gbɛtɔ", "jinukun", "lɛnyiwema", "mɛyiyiwema", "caki", "kpɔnwun",
        ):
            return ContextResolution("yí", "yí_verb_take_receive")
        if next1 in PLACES_AND_DIRS or next1 in ("dɔn", "nu", "tɔ", "xu", "ali", "kplɔn", "sa", "xɔ", "ɖu", "hun", "ɖo", "sɔ", "vɔ", "lɛ"):
            return ContextResolution("yi", "yi_verb_go")
        return None

    # --- 11. wa / wá ---
    if base == "wa":
        if (
            prev1 in ("azɔ", "nu", "nǔ")
            or next1 in ("azɔ", "ɖagbe")
            or (next1 in ("nu", "nǔ") and next2 not in ("mi", "we", "ye", "mɛ", "vi"))
        ):
            return ContextResolution("wa", "wa_verb_do_work")
        if (
            next1 in PLACES_AND_DIRS
            or next1 in ("yi", "ɖo", "huzu", "jɛ", "gɔ", "lɛ", "kpɔn", "xɔ", "sa", "nu", "xwe", "xwé", "bɛ", "sɔ", "ɖekpo", "wɛ")
            or prev1 in ("lɛkɔ", "bo", "na", "ko", "nɔ")
        ):
            return ContextResolution("wá", "wá_verb_come")
        return None

    # --- 12. sɔ / sɔ́ ---
    if base == "sɔ":
        if prev1 in ("sin", "ɖo") or next1 in ("zanzan", "gbadanu", "e", "gudo", "sibigbe", "na", "ɔ"):
            if next1 == "na" and _has_in_window(bases, idx + 1, idx + 6, "a"):
                return ContextResolution("sɔ́", "sɔ́_no_longer")
            return ContextResolution("sɔ", "sɔ_noun_tomorrow_yesterday")
        if (
            next1 in ("ɖo", "nɔ", "sixu", "si", "yi", "mɔ", "nu", "vɛ", "wa")
            or _has_in_window(bases, idx + 1, idx + 7, frozenset({"a", "o"}))
        ) and prev1 in ("ma", "un", "e", "ye", "mi", "a", "bo", "bɔ", "ɔ", "lɛ"):
            return ContextResolution("sɔ́", "sɔ́_no_longer_or_take")
        if next1 in ("mi", "wema", "wɛma", "nu", "courant", "ye", "zɛn", "kɛn", "akwɛwema", "mɛɖedogesiwema", "tɛnkpɔn", "ɖevo", "nǔ"):
            return ContextResolution("sɔ́", "sɔ́_verb_take")
        return None

    # --- 13. tɔn / tɔ́n ---
    if base == "tɔn":
        if prev1 == "lɛ":
            if prev2 in (SUBJECT_PRONOUNS | TAM_MARKERS):
                return ContextResolution("tɔ́n", "tɔ́n_verb_exit_after_lɛ")
            return ContextResolution("tɔn", "tɔn_possessive_after_plural")
        if prev1 in (TAM_MARKERS - {"lɛ"}) or next1 in ("sin", "kun", "yi", "gbɛ", "e", "o"):
            return ContextResolution("tɔ́n", "tɔ́n_verb_exit")
        if prev1 is not None and prev1 not in TAM_MARKERS and prev1 not in CONJUNCTIONS:
            return ContextResolution("tɔn", "tɔn_3sg_possessive")
        return None

    # --- 14. tɔ / tɔ́ ---
    if base == "tɔ":
        if next1 in POSSESSIVES:
            return ContextResolution("tɔ́", "tɔ́_noun_father")
        if next1 in ("ɔ", "ji", "mɛ", "to", "gudo") or prev1 == "ɖo":
            return ContextResolution("tɔ", "tɔ_noun_river")
        return None

    # --- 15. to / tó ---
    if base == "to":
        if prev1 in ("ɔ", "xu", "tɔ", "ali"):
            return ContextResolution("tó", "tó_postposition_shore")
        if next1 in ("ɔ", "ce", "towe", "tɔn", "mitɔn", "yetɔn", "ɖe", "ɖevo", "ahan", "atinsinsɛn", "nu", "yɛsun"):
            return ContextResolution("to", "to_noun_country_or_arrange")
        return None

    # --- 16. xwe / xwé ---
    if base == "xwe":
        if next1 in NUMERAL_WORDS or next1 in ("elɔ", "enɛ", "e", "yɔyɔ", "fifo", "ji", "mille", "afɔ", "afɔwo") or prev1 in ("ɖu", "sin"):
            return ContextResolution("xwe", "xwe_noun_year_festival")
        if next1 in ("ɔ", "tɔn", "ce", "towe", "mitɔn", "yetɔn", "gbe") or prev1 in ("ɖo", "jla", "nɔ", "gba"):
            return ContextResolution("xwé", "xwé_noun_house")
        return None

    # --- 17. ko / kó ---
    if base == "ko":
        if prev1 in ("kpɔnwun", "cɛju", "azan", "kanɖe", "afɔ", "afɔwo", "ganxixo", "xwe", "caki") or next1 in ("nukun", "atɔɔn", "ji", "wɛ", "mɛ", "nu", "nǔ"):
            return ContextResolution("ko", "ko_twenty_or_laugh")
        if prev1 in (SUBJECT_PRONOUNS | frozenset({"ɔ", "lɛ", "ma", "ka", "na", "e", "zan"})) and next1 in (COMMON_VERBS | frozenset({"ɖo", "sɔgbe", "jɛ", "ku", "tlɛ", "wa", "yi", "mɔ", "ɖɔ", "xɔ", "sa", "ze", "do", "blo", "vɔ", "lɛ"})):
            return ContextResolution("kó", "kó_perfect_already")
        return None

    # --- 18. gbe / gbé ---
    if base == "gbe":
        if prev1 in ("tintɔn", "yiyi", "xɔxɔ", "ɖuɖu", "kplɔn", "wiwa") or (_has_in_window(bases, idx - 3, idx, "ja") and (idx == n - 1 or next1 in ("hun", "ɔ"))):
            return ContextResolution("gbé", "gbé_purpose_postposition")
        if prev1 in ("yi", "do", "fun", "tɔn", "mitɔn", "yetɔn", "ɔ", "elɔ", "enɛ", "azǎn", "azan", "xwe", "afɔtɔn", "gɔ", "nukɔntɔn") or next1 in ("ɖokpo", "ɔ", "e", "a"):
            return ContextResolution("gbe", "gbe_voice_language_day")
        return None

    # --- 19. gbɛ / gbɛ́ / gbɛ̌ ---
    if base == "gbɛ":
        if next1 in ("ɔ", "ce", "towe", "tɔn", "mitɔn", "yetɔn", "mɛ", "ganji", "na"):
            return ContextResolution("gbɛ", "gbɛ_noun_life")
        if prev1 in (SUBJECT_PRONOUNS | TAM_MARKERS | frozenset({"ɔ", "lɛ"})) or next1 in ("ɖɔ", "nu", "nɛnnu", "zogbɛn", "tomɛyiyiwema"):
            return ContextResolution("gbɛ́", "gbɛ́_verb_refuse")
        return None

    # --- 20. ma / má / mǎ ---
    if base == "ma":
        if prev1 == "ɖɔ" and next1 in (COMMON_VERBS | frozenset({"nɔ", "lɛkɔ", "nɔte", "yi", "sɔ", "gbɔjɛ", "ɖisa", "to"})):
            return ContextResolution("má", "má_1sg_subjunctive")
        if prev1 in ("ni", "bo") and next1 in (COMMON_VERBS | frozenset({"ka", "ɖo", "wa", "ɖu", "sin", "na"})):
            return ContextResolution("má", "má_subjunctive_negation")
        if (idx == 0 or prev1 in ("enyi", "nu", "e", "un", "a", "mi", "ye", "ɔ", "lɛ", "kɛnklɛn", "bo", "bɔ")) and next1 in (COMMON_VERBS | TAM_MARKERS | frozenset({"sɔ", "ko", "ɖo", "ka", "nyi", "kpewu", "lɛ"})):
            return ContextResolution("ma", "ma_negation")
        if prev1 in ("kpodo", "kpo", "ɖa", "sa", "xɔ") and next1 in ("e", "ɔ", "lɛ"):
            return ContextResolution("mǎ", "mǎ_noun_leafy_green")
        return None

    # --- 21. sin / sín ---
    if base == "sin":
        if prev1 in ("nu", "hu", "wun", "lɔ") or next1 in ("xomɛ", "mɛ", "nabi", "e", "ɖesu", "ta", "mi"):
            return ContextResolution("sin", "sin_water_or_anger")
        if (
            next1 in DAYS_AND_TIME
            or next1 in PLACES_AND_DIRS
            or next1 in (
                "vu", "hwenu", "azan", "xwe", "sun", "aklunɔzangbla", "sɛgbla",
                "asya", "wema", "hɔn", "gan", "akwɛ", "acɛ", "nukɔn", "tɛnmɛ",
                "kplé", "alɔwliwli", "weɖuɖu", "to", "ali", "tɔ", "xu", "xɔ",
                "afɔmɛ", "nyikɔ", "nu", "fɔ", "sɔ", "akpa", "bǐbɛmɛ", "bibɛmɛ",
                "gbe", "hlɔnhlɔn", "hun", "cɛnji",
            )
        ):
            return ContextResolution("sín", "sín_prep_from_since")
        if prev1 in ("ɔ", "lɛ", "ce", "towe", "tɔn", "mitɔn", "yetɔn") and next1 not in ("xomɛ", "mɛ"):
            return ContextResolution("sín", "sín_genitive_prep")
        return None

    # --- 22. sa / sá ---
    if base == "sa":
        if prev1 in ("elɔ", "enɛ", "ɔ", "mangatín", "mangatin", "atin", "sɛn"):
            return ContextResolution("sá", "sá_postposition_or_coat")
        if prev1 in (TAM_MARKERS | SUBJECT_PRONOUNS | frozenset({"bo", "na", "nɔ"})) or next1 == "wɛ":
            return ContextResolution("sa", "sa_verb_sell")
        return None

    # --- 23. su / sú ---
    if base == "su":
        if next1 in ("hɔn", "akwɛ", "kwɛ", "aɖu", "atinkɛn", "xo", "xó"):
            return ContextResolution("sú", "sú_verb_close_pay")
        if next1 in ("ganji", "tawun") or (idx == n - 1 and prev1 in TAM_MARKERS):
            return ContextResolution("su", "su_verb_grow")
        return None

    # --- 24. ta / tá ---
    if base == "ta":
        if (idx == 0 or prev1 in ("ɔ", "wɛ", "ɖo", "do", "sin", "e", "xwe", "gle")) and (next1 in ("ɖo", "nuvo", "ɔ", "bo") or idx == n - 1):
            return ContextResolution("ta", "ta_noun_head_top")
        if prev1 in ("lɛ", "e", "ɔ") and next1 in ("bo", "ganji"):
            return ContextResolution("tá", "tá_verb_shine_light")
        return None

    # --- 25. mɛ / mɛ́ ---
    if base == "mɛ":
        if prev1 in ("e", "tɔn") and (idx == n - 1 or next1 in ("e", "ɔ", "tawun", "kanɖe")):
            return ContextResolution("mɛ́", "mɛ́_stative_clean")
        return ContextResolution("mɛ", "mɛ_person_or_in", confidence="high")

    # --- 26. vɔ / vɔ́ ---
    if base == "vɔ":
        if next1 in (COMMON_VERBS | frozenset({"kpla", "nyi", "blo", "fɔn", "lɛ"})):
            return ContextResolution("vɔ́", "vɔ́_auxiliary_again")
        if prev1 in ("na", "jɛ", "ko"):
            return ContextResolution("vɔ", "vɔ_verb_finish")
        return None

    # --- 27. wu / wú / wǔ ---
    if base == "wu":
        if prev1 in ("lɛ", "ya"):
            return ContextResolution("wǔ", "wǔ_body_locution")
        if prev1 in ("enɛ", "e", "ɔ", "lɛ", "do", "dɔ", "kan", "nu", "gbe", "kpɛ", "ɖokpo", "gbɔjɛ", "xɔ", "xwe", "tɔn", "ce") or next1 == "ɔ":
            return ContextResolution("wú", "wú_postposition_about_on")
        return None

    # --- 28. fi / fí ---
    if base == "fi":
        if prev1 in ("ɖo", "wa", "sin", "kpɔn", "lɛ", "akpa") or next1 in ("ɔ", "elɔ", "enɛ", "bi", "e", "ɖe", "bo"):
            return ContextResolution("fí", "fí_place_here")
        if next1 in ("akwɛ", "kwɛ", "mɔto", "agban", "nu"):
            return ContextResolution("fi", "fi_verb_steal")
        return None

    # --- 29. hun / hǔn ---
    if base == "hun":
        if next1 in ("hɔn", "gbavi", "xɔ", "kɔnyi", "ɖablaxɔsa", "akwɛzinzan"):
            return ContextResolution("hun", "hun_verb_open")
        if next1 in ("tɔn", "ɖiɖa", "ce", "towe", "mɛ") and prev1 not in ("mɔ", "sin"):
            return ContextResolution("hun", "hun_noun_blood")
        if prev1 in ("a", "mɔ", "gbe", "azɔmɛ", "sin", "kutɔnu", "parakou", "mɛ", "ji", "we", "lɛ") or next1 in ("ɔ", "na", "ma", "ylɔ", "e", "a"):
            return ContextResolution("hǔn", "hǔn_vehicle_or_therefore")
        return None

    # --- 30. kan / kán ---
    if base == "kan":
        if next1 == "wezun" or prev1 == "wezun":
            return ContextResolution("kán", "kán_run_wezun")
        if next1 in ("ji", "wu", "kpla"):
            return ContextResolution("kan", "kan_thread_line")
        return None

    # --- 31. kpa / kpá ---
    if base == "kpa":
        if prev1 in ("ɔ", "towe", "ce", "gba", "e", "lɛ") or next1 in ("e", "ɔ", "a", "nu"):
            return ContextResolution("kpá", "kpá_postposition_near")
        return None

    # --- 32. kpo / kpó ---
    if base == "kpo":
        if next1 == "ɖo" or prev1 in ("lɛ", "ɔ", "e", "kpodo", "we", "atɔn", "ɖokpo", "gbe", "tɔn", "ce") or _has_in_window(bases, idx + 1, idx + 8, "kpo"):
            return ContextResolution("kpó", "kpó_with_or_still")
        if prev1 in ("e", "akwɛ", "emitɔn", "ɖe") and next1 in ("o", "abǎhwɛn", "abahwɛn"):
            return ContextResolution("kpo", "kpo_verb_remain_lower")
        return None

    # --- 33. gbɔ / gbɔ̌ ---
    if base == "gbɔ":
        if prev1 in (SUBJECT_PRONOUNS | TAM_MARKERS | frozenset({"hwɛ", "un", "na", "nɔ", "ka", "do", "ma"})) or next1 in ("hwenu", "akpa", "azɔn", "mislasla", "bo", "ɖo"):
            return ContextResolution("gbɔ", "gbɔ_heal_delay_forgo")
        return None

    # --- 34. ni / ní / n'i ---
    if base == "ni":
        if prev1 in ("ku", "ɖɔ", "vivi", "na", "sɛdo", "nuti"):
            return ContextResolution("n'i", "n'i_contraction_nu_i")
        if prev1 in (SUBJECT_PRONOUNS | frozenset({"ɔ", "lɛ", "ɖɔ", "bonu"})) and next1 in (COMMON_VERBS | TAM_MARKERS):
            return ContextResolution("ní", "ní_subjunctive")
        return None

    # --- 35. si / sí ---
    if base == "si":
        if prev1 in ("e", "a", "un", "mi", "ye", "emi", "sɔ", "akwɛ") and next1 in (COMMON_VERBS | frozenset({"nɔ", "ɖo", "kpla", "blo", "flin", "nu", "kpe", "xɔ", "ze"})):
            return ContextResolution("si", "si_short_modal_can")
        if next1 in ("mɛxo", "mɛjitɔ", "tɔ", "nɔ") or prev1 == "ɔ":
            return ContextResolution("sí", "sí_respect_or_authority")
        return None

    # --- 36. kɔ / kɔ́ ---
    if base == "kɔ":
        if next1 == "ci":
            return ContextResolution("kɔ", "kɔ_noun_neck")
        if next1 in ("mɛ", "ɔ") or prev1 == "ɖo":
            return ContextResolution("kɔ́", "kɔ́_noun_soil_sand")
        return None

    # --- 37. jɛ / jɛ́ ---
    if base == "jɛ":
        if prev1 == "myɔ" or next1 == "myɔ":
            return ContextResolution("jɛ́", "jɛ́_verb_burn")
        if next1 in ("ali", "kɔn", "ayi", "ji", "vɔ", "gbɛtɔ", "zanzan", "gbadanu", "caki", "koklo", "ɖiɖekpo", "do", "nukɔn", "gege", "kpɛɖe", "nu", "wɛ") or prev1 in ("awa", "ɖu", "ko", "na", "nɔ", "bo", "bɔ", "e"):
            return ContextResolution("jɛ", "jɛ_fall_start_salt")
        return None

    # --- 38. lɛ / lɛ́ ---
    if base == "lɛ":
        if next1 == "wu":
            return ContextResolution("lɛ", "lɛ_verb_wash")
        return ContextResolution("lɛ́", "lɛ́_plural_or_again")

    # --- 39. ji / jí / jǐ ---
    if base == "ji":
        if next1 in ("hwenu", "ma", "ja", "e", "ɔ") and prev1 in (None, "ɖo", "nu", "enyi", "bɔ", "ɖɔ"):
            return ContextResolution("jǐ", "jǐ_noun_rain")
        if prev1 in ("yi", "ɖo", "sɛ") and next1 in ("ɔ", "a", "nu"):
            return ContextResolution("jǐ", "jǐ_upward_direction")
        if prev1 in ("ye", "e", "na", "nɔ", "han") and next1 in ("vi", "vǐ", "wɛ"):
            return ContextResolution("ji", "ji_verb_birth_sing")
        if prev1 in (
            "ɔ", "lɛ", "ce", "towe", "tɔn", "mitɔn", "yetɔn", "ali", "tavo",
            "tɔ", "xu", "kɛkɛ", "alɔkan", "nukun", "jɛ", "tɛ", "ɖ'e", "ɖe",
            "a", "televiziɔn", "ɛntɛnɛti", "banc", "parc", "agban", "kan",
            "xwe", "agbɔn", "dɔ", "susú", "susu", "ɖiɖekpo", "nyi", "nyí", "gege",
        ):
            return ContextResolution("jí", "jí_postposition_on")
        return None

    # --- 40. nukun -> nukún / nǔkún ---
    if base == "nukun":
        if prev1 in NUMERAL_WORDS or next1 in NUMERAL_WORDS or prev1 in ("ɖo", "kpe", "kpé", "ɖiɖo") or next1 in ("ce", "towe", "tɔn", "ji", "ɖo", "ɖiɖo"):
            return ContextResolution("nukún", "nukún_numeral_or_eye")
        if next1 in ("lɛ", "yiya"):
            return ContextResolution("nǔkún", "nǔkún_noun_seed")
        return None

    # --- 41. gan -> gan / gǎn ---
    if base == "gan":
        if next1 in NUMERAL_WORDS or next1 in ("nabi", "xo", "gudo") or (next1 == "ɔ" and next2 == "na"):
            return ContextResolution("gan", "gan_noun_hour")
        if next1 in ("lɛ", "ɔ", "tɔn", "ce") or prev1 in ("hu", "sin"):
            return ContextResolution("gǎn", "gǎn_chief_or_surpass")
        return None

    # --- 42. nyi -> nyí / nyi ---
    if base == "nyi":
        if next1 in ("ji", "tawun") and prev1 in ("tɔn", "koklo", "e"):
            return ContextResolution("nyi", "nyi_raise_blow")
        if prev1 in ("wɛ", "na", "nɔ", "ma", "kun", "e", "vɔ", "lɛ", "a", "mi", "ye", "tɔn", "ɔ", "ɖetɛ", "tɛ", "bǔninɔ", "buninɔ"):
            return ContextResolution("nyí", "nyí_copula_be")
        return None

    # --- 43. ɖu -> ɖu / ɖú ---
    if base == "ɖu":
        if prev1 == "we" or next1 == "we":
            return ContextResolution("ɖú", "ɖú_dance_we")
        if next1 in ("nu", "nǔ", "le", "xwe", "axɔ", "jɛ", "ajɔ", "wɔxuxu", "mɔlikun", "ɖ'e", "wɛ", "mi", "tɔn") or prev1 in ("nu", "nǔ", "nuti", "aɖu"):
            return ContextResolution("ɖu", "ɖu_eat_win")
        return None

    # --- 44. xo -> xo / xó ---
    if base == "xo":
        if prev1 in ("ɖɔ", "su", "yi", "gbo") or next1 in ("do", "ɖo", "ɔ", "ce", "towe", "tɔn", "e", "mi"):
            return ContextResolution("xó", "xó_noun_speech")
        if prev1 in ("gan", "tɔn", "ɔ", "bɔlu", "nɔ", "na", "kati") or next1 in ("a", "o", "kati", "sipa", "bɔlu", "wɛ"):
            return ContextResolution("xo", "xo_verb_hit_ring")
        return None

    # --- 45. xa -> xa / xá ---
    if base == "xa":
        if next1 in ("ɔ", "mitɔn", "yetɔn", "mɛ", "tɔn", "hagbɛ", "azɔgbɛ", "mi"):
            return ContextResolution("xá", "xá_district_or_with")
        if prev1 in ("ɖo", "kple", "ɖe", "wɛ") and next1 not in ("wema", "wɛma", "nu", "coran"):
            return ContextResolution("xá", "xá_prep_or_district")
        if next1 in ("wema", "wɛma", "nu", "wɛ") or prev1 in ("ko", "na", "nɔ", "lɛ", "coran"):
            return ContextResolution("xa", "xa_verb_read")
        return None

    # --- 46. zan -> zan / zán / zǎn ---
    if base == "zan":
        if next1 in ("elɔ", "enɛ", "xoxo", "kuku", "ko", "ku", "tɔn", "ɔ") and prev1 not in ("ɖo", "mɛ"):
            if next1 in ("lɛ", "ɔ") and prev1 in ("ɔ", "bɔ"):
                return ContextResolution("zan", "zan_noun_mat_bed")
            return ContextResolution("zǎn", "zǎn_noun_night")
        if prev1 in ("e", "nɔ", "na", "fɔn") and next1 in ("sinmɛ", "hwenu", "tɛnmɛ", "bo"):
            return ContextResolution("zán", "zán_verb_use")
        if prev1 == "fɔn":
            return ContextResolution("zǎn", "zǎn_early_morning")
        return None

    # --- 47. jlo -> jló / jlǒ ---
    if base == "jlo":
        if prev1 in ("ɖo", "ɖó"):
            return ContextResolution("jlǒ", "jlǒ_noun_desire")
        if prev1 in (SUBJECT_PRONOUNS | frozenset({"nɔ", "ka", "lɛ"})) or next1 in ("na", "mi", "tawun"):
            return ContextResolution("jló", "jló_verb_want")
        return None

    # --- 48. nɛ -> nɛ́ / nɛ̌ ---
    if base == "nɛ":
        if idx == 0 or next1 in ("a", "mi", "e", "un", "ye"):
            return ContextResolution("nɛ̌", "nɛ̌_interrogative_how")
        if prev1 in ("ɔ", "mɔ", "jɛn", "e", "ɖe"):
            return ContextResolution("nɛ́", "nɛ́_presentative")
        return None

    # --- 49. gɔn -> gɔn / gɔ́n ---
    if base == "gɔn":
        if prev1 in ("lɛ", "ce", "towe", "tɔn", "mitɔn", "yetɔn", "ɔ", "mi", "e") and next1 not in ("azɔmɛ", "gletoxo", "nu"):
            return ContextResolution("gɔ́n", "gɔ́n_postposition_at")
        if next1 in ("azɔmɛ", "gletoxo", "nu") or prev1 in ("nɔ", "na", "ma"):
            return ContextResolution("gɔn", "gɔn_verb_miss_absent")
        return None

    # --- 50. kun -> kun / kún ---
    if base == "kun":
        if next1 in ("na", "nyi", "kpa"):
            return ContextResolution("kún", "kún_emphatic_negation")
        if next1 in ("mɔto", "do", "hun", "zokɛkɛ") or prev1 in ("tɔn", "nɔ", "na"):
            return ContextResolution("kun", "kun_verb_drive_dig")
        return None

    # --- 51. we -> we / wě ---
    if base == "we":
        if prev1 == "ɖe" and next1 == "xa":
            return ContextResolution("wě", "wě_noun_advice")
        return ContextResolution("we", "we_two_or_2sg_or_dance")

    # --- 52. ayi -> ayi / ayǐ ---
    if base == "ayi":
        if prev1 in ("jɛ", "jinjɔn", "ɖe") or next1 in ("nɔ", "ɔ"):
            if prev1 == "ɖe" and next1 == "ɖ'ayi":
                return ContextResolution("ayi", "ayi_noun_mind")
            return ContextResolution("ayǐ", "ayǐ_ground_earth")
        if prev1 in ("ɖo", "bo") and next1 in ("wu", "tɔn"):
            return ContextResolution("ayi", "ayi_mind_attention")
        return None

    # --- 53. din -> din / dín ---
    if base == "din":
        if prev1 in ("na", "mɛ", "axi") and next1 in ("wɛ", "cɛju", "a"):
            return ContextResolution("dín", "dín_pass_excess")
        return ContextResolution("din", "din_adverb_now")

    # --- 54. ba -> ba / bǎ ---
    if base == "ba":
        if prev1 == "blo":
            return ContextResolution("bǎ", "bǎ_summary_level")
        if next1 in ("wɛ", "jɔnɔ", "we", "nɔvi", "nylɔylɔvi", "na", "avɔ", "azɔ") or prev1 in ("yi", "nɔ", "na", "mi"):
            return ContextResolution("ba", "ba_verb_search_visit")
        return None

    # --- 55. mɔ -> mɔ / mɔ̌ ---
    if base == "mɔ":
        if prev1 in ("nyi", "ɖo", "mɛ", "atɔn", "we", "ɖokpo", "kanweko", "nabi") or next1 in ("a", "hun", "din", "kpo"):
            return ContextResolution("mɔ̌", "mɔ̌_adverb_thus_about")
        if prev1 in (SUBJECT_PRONOUNS | TAM_MARKERS | frozenset({"bo", "bɔ", "e", "mi", "ye"})) or next1 in ("tɛn", "akwɛ", "hun", "wuntun", "mɛ", "nu", "vi", "mɔto", "ajɔxɔ", "ɖɔ"):
            return ContextResolution("mɔ", "mɔ_verb_see_find")
        return None

    # --- 56. akpa -> akpa / akpá ---
    if base == "akpa":
        if prev1 in ("gbɔ", "ɖo") and next1 in ("kpɛvi", "lɛ"):
            return ContextResolution("akpa", "akpa_noun_wound")
        if prev1 in ("ɖo", "sin", "do") or next1 in ("ce", "towe", "tɔn", "mitɔn", "fi", "e", "ɖevo", "nu"):
            return ContextResolution("akpá", "akpá_side_promise")
        return None

    # --- 57. hɔn -> hɔn / hɔ́n ---
    if base == "hɔn":
        if prev1 in ("ayi", "nɔ", "na") and prev2 in ("ayi", "cobɔ"):
            return ContextResolution("hɔ́n", "hɔ́n_verb_dawn")
        if prev1 in ("hun", "su", "jo", "sin") or next1 in ("ɔ", "lɛ", "do", "nu", "zanzan"):
            return ContextResolution("hɔn", "hɔn_noun_door")
        return None

    # --- 58. sɛ -> sɛ / sɛ́ ---
    if base == "sɛ":
        if next1 in ("ɖokpo", "ɔ"):
            return ContextResolution("sɛ", "sɛ_noun_week")
        if next1 in ("gba", "caki", "kpɔnwun", "tɛn", "ɖ'e", "azinkpo") or prev1 in (SUBJECT_PRONOUNS | TAM_MARKERS):
            return ContextResolution("sɛ́", "sɛ́_verb_send_move")
        return None

    # --- 59. hwɛ -> hwɛ / hwɛ̌ ---
    if base == "hwɛ":
        if prev1 in ("ɖɔ", "hu") or next1 in ("gbɔ", "gbo", "lo"):
            return ContextResolution("hwɛ", "hwɛ_noun_case_matter")
        if next1 in ("cobo", "cobɔ", "nu") or idx == n - 1:
            return ContextResolution("hwɛ̌", "hwɛ̌_adverb_first")
        return None

    # --- 60. tɛ -> tɛ / tɛ́ ---
    if base == "tɛ":
        if next1 in ("ɖɛ", "ci", "ɛ"):
            return ContextResolution("tɛ", "tɛ_verb_press_stick")
        if prev1 in ("nuɖuɖu", "jinukun", "azɔwiwa", "fi", "ɖe") or next1 in ("do", "xo", "ka", "ɖie"):
            return ContextResolution("tɛ́", "tɛ́_interrogative_or_attach")
        return None

    # --- 61. xwedo -> xwédo / xwedó ---
    if base == "xwedo":
        if next1 in ("ɔ", "ce", "towe", "tɔn", "mitɔn", "yetɔn", "e") or prev1 in ("d'alɔ", "alɔ"):
            return ContextResolution("xwédo", "xwédo_noun_household")
        if prev1 in (SUBJECT_PRONOUNS | TAM_MARKERS | frozenset({"lɛ", "bo", "nu"})):
            return ContextResolution("xwedó", "xwedó_verb_follow")
        return None

    # --- 62. dasa -> dasa / dǎsa ---
    if base == "dasa":
        if next1 in ("ali", "dogbo", "tɔ", "ɔ"):
            return ContextResolution("dǎsa", "dǎsa_verb_cross")
        if prev1 in ("ɖo", "nyɔnu", "sin"):
            return ContextResolution("dasa", "dasa_toponym")
        return None

    # --- 63. wewe -> wěwe / wěwé ---
    if base == "wewe":
        if prev1 in ("gan", "kanɖe", "kanwe", "azan") or next1 in ("hwemɛ", "mɛ", "gɔ", "mɛɖe", "mɛɖebu"):
            return ContextResolution("wěwe", "wěwe_twelve")
        if prev1 in ("awu", "avɔ", "xɔ", "mɔto", "wema"):
            return ContextResolution("wěwé", "wěwé_white")
        return None

    # --- 64. asi -> asi / así ---
    if base == "asi":
        if prev1 in ("ɖo", "sin"):
            return ContextResolution("así", "así_hand_possession")
        if next1 in POSSESSIVES or prev1 in ("kpo", "kpodo"):
            return ContextResolution("asi", "asi_noun_wife")
        return None

    # --- 65. zɔ -> zɔ / zɔ́ ---
    if base == "zɔ":
        if prev1 in ("ɖo", "nɔ"):
            return ContextResolution("zɔ", "zɔ_adverb_far")
        if prev1 in ("zogbɛn", "mɛsi", "azɔ"):
            return ContextResolution("zɔ́", "zɔ́_short_work")
        return None

    return None
