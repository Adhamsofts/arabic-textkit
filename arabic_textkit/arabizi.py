"""Rule-based Arabizi (chat Arabic in Latin letters) -> Arabic script.

Targets Egyptian/Levantine-style chat spelling: 3=ع 7=ح 5=خ 2=ء 6=ط 8=غ 9=ق.
Romanization drops short vowels, so this is lossy: a small lexicon of very common
words fixes the cases rules cannot, everything else is a best-effort guess.
"""
import re

LEXICON = {
    "shokran": "شكرا", "shukran": "شكرا", "mesh": "مش", "msh": "مش", "ana": "أنا",
    "inta": "إنت", "enta": "إنت", "inti": "إنتي", "enti": "إنتي", "ezayak": "إزيك",
    "ezzayak": "إزيك", "ezayek": "إزيك", "ezzay": "إزاي", "ezay": "إزاي",
    "aywa": "أيوه", "ayowa": "أيوه", "la": "لا", "yalla": "يلا", "yala": "يلا",
    "kwayes": "كويس", "kwayis": "كويس", "kowayes": "كويس", "tamam": "تمام",
    "habibi": "حبيبي", "7abibi": "حبيبي", "habibti": "حبيبتي", "7abibti": "حبيبتي",
    "inshallah": "إن شاء الله", "insha2allah": "إن شاء الله", "inshaallah": "إن شاء الله",
    "alhamdulillah": "الحمد لله", "el7amdulillah": "الحمد لله", "elhamdulillah": "الحمد لله",
    "allah": "الله", "wallahi": "والله", "walahi": "والله", "salam": "سلام",
    "marhaba": "مرحبا", "ahlan": "أهلا", "sa7": "صح", "saa7": "صح",
    "a3raf": "أعرف", "bas": "بس", "kda": "كده", "keda": "كده", "dah": "ده", "da": "ده",
    "di": "دي", "dy": "دي", "fe": "في", "fi": "في", "min": "من", "3ala": "على", "ala": "على",
    "ya3ni": "يعني", "yaany": "يعني", "e7na": "إحنا", "ehna": "إحنا", "ew3a": "إوعى",
    "mohamed": "محمد", "mo7amed": "محمد", "ahmed": "أحمد", "a7med": "أحمد",
    "masr": "مصر", "ma9r": "مصر", "3arabi": "عربي", "3arabia": "عربية",
    "7aga": "حاجة", "haga": "حاجة", "lesa": "لسه", "lessa": "لسه", "bardo": "برضو",
    "bardu": "برضو", "awi": "أوي", "awy": "أوي", "kteer": "كتير", "kter": "كتير",
    "tab3an": "طبعا", "ma3lesh": "معلش", "ma3leesh": "معلش", "la2": "لأ",
}

_DIGITS = {"2": "ء", "3": "ع", "5": "خ", "6": "ط", "7": "ح", "8": "غ", "9": "ق"}
_DIGRAPHS = {"sh": "ش", "kh": "خ", "gh": "غ", "th": "ث", "dh": "ذ", "ch": "ش",
             "3'": "غ", "7'": "خ", "9'": "ظ", "6'": "ظ", "2'": "ء"}
_LONG = {"aa": "ا", "ee": "ي", "ii": "ي", "oo": "و", "uu": "و", "ou": "و", "ei": "ي", "ay": "ي", "aw": "و"}
_LETTERS = {"b": "ب", "t": "ت", "g": "ج", "j": "ج", "d": "د", "r": "ر", "z": "ز", "s": "س",
            "f": "ف", "q": "ق", "k": "ك", "l": "ل", "m": "م", "n": "ن", "h": "ه", "w": "و",
            "y": "ي", "p": "ب", "v": "ف", "x": "كس", "c": "ك"}
_VOWELS = set("aeiou")
_WORD = re.compile(r"[A-Za-z0-9']+")


def _convert_word(w: str) -> str:
    lw = w.lower()
    if lw in LEXICON:
        return LEXICON[lw]
    out = []
    i, n = 0, len(lw)
    while i < n:
        two = lw[i:i + 2]
        c = lw[i]
        if two in _DIGRAPHS:
            out.append(_DIGRAPHS[two]); i += 2; continue
        if two in _LONG:
            out.append(_LONG[two]); i += 2; continue
        if c in _DIGITS:
            out.append(_DIGITS[c]); i += 1; continue
        if c == "'":
            i += 1; continue
        if c in _VOWELS:
            first, last = i == 0, i == n - 1
            if first:
                out.append("ا")
            elif last:
                out.append({"a": "ا", "i": "ي", "o": "و", "u": "و", "e": ""}[c])
            elif c == "i":
                out.append("ي")
            elif c in "ou":
                out.append("و")
            # medial a / e are dropped (usually unwritten)
            i += 1; continue
        out.append(_LETTERS.get(c, c)); i += 1
    return "".join(out)


def arabizi_to_arabic(text: str) -> str:
    """Convert Latin-letter Arabic words to Arabic script, leaving other text alone.
    Words are matched as [A-Za-z0-9']+, so plain numbers like '2024' stay numbers
    unless mixed with letters."""
    def repl(m):
        w = m.group(0)
        if w.isdigit():
            return w
        return _convert_word(w)
    return _WORD.sub(repl, text)
