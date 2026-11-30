import re
import unicodedata

# Harakat, tanween, shadda, sukun, dagger alif, Quranic marks.
_DIACRITICS = re.compile("[\u0610-\u061A\u064B-\u065F\u0670\u06D6-\u06DC\u06DF-\u06E8\u06EA-\u06ED]")
_TATWEEL = "\u0640"

_LETTER_MAP = {
    # alef variants -> bare alef
    "أ": "ا", "إ": "ا", "آ": "ا", "ٱ": "ا",
    # alef maqsura -> ya
    "ى": "ي",
    # Persian/Urdu look-alikes seen in scraped text
    "ک": "ك", "ی": "ي", "ې": "ي", "ہ": "ه", "ھ": "ه", "ۀ": "ه",
}
_HAMZA_MAP = {"ؤ": "و", "ئ": "ي"}

_PUNCT = re.compile(r"[\u060C\u061B\u061F\u066A-\u066D\u06D4!\"#$%&'()*+,\-./:;<=>?@\[\\\]^_`{|}~«»…“”‘’]")
_WS = re.compile(r"\s+")


def strip_diacritics(text: str) -> str:
    return _DIACRITICS.sub("", text)


def strip_tatweel(text: str) -> str:
    return text.replace(_TATWEEL, "")


def normalize_letters(text: str, *, alef: bool = True, ya: bool = True,
                      teh_marbuta: bool = False, hamza_carriers: bool = False) -> str:
    """Unify letter variants. Lossy by design; each step can be turned off."""
    out = []
    for ch in text:
        if ch in _LETTER_MAP:
            if ch in "أإآٱ" and not alef:
                out.append(ch)
            elif ch == "ى" and not ya:
                out.append(ch)
            else:
                out.append(_LETTER_MAP[ch])
        elif hamza_carriers and ch in _HAMZA_MAP:
            out.append(_HAMZA_MAP[ch])
        elif teh_marbuta and ch == "ة":
            out.append("ه")
        else:
            out.append(ch)
    return "".join(out)


def collapse_repeats(text: str, max_repeat: int = 2) -> str:
    """Shorten stretched letters: 'مشششش' -> 'مشش', 'هههههه' -> 'هه'."""
    if max_repeat < 1:
        raise ValueError("max_repeat must be >= 1")
    return re.sub(r"(.)\1{%d,}" % max_repeat, lambda m: m.group(1) * max_repeat, text)


def strip_punctuation(text: str) -> str:
    return _PUNCT.sub(" ", text)


def normalize(text: str, *, diacritics: bool = True, tatweel: bool = True,
              letters: bool = True, teh_marbuta: bool = False,
              hamza_carriers: bool = False, repeats: int | None = None,
              punctuation: bool = False) -> str:
    """One-call normalization. Defaults are conservative (no ة->ه, no hamza merge)."""
    text = unicodedata.normalize("NFKC", text)  # also folds Arabic presentation forms
    if diacritics:
        text = strip_diacritics(text)
    if tatweel:
        text = strip_tatweel(text)
    if letters:
        text = normalize_letters(text, teh_marbuta=teh_marbuta, hamza_carriers=hamza_carriers)
    if repeats:
        text = collapse_repeats(text, repeats)
    if punctuation:
        text = strip_punctuation(text)
    return _WS.sub(" ", text).strip()
