import re

_TOKEN = re.compile(
    r"[\u0621-\u063A\u0641-\u065F\u0670\u066E-\u06D3\u06FA-\u06FF\u0640]+"  # Arabic words
    r"|[A-Za-z]+(?:'[A-Za-z]+)?"                                           # Latin words
    r"|[0-9\u0660-\u0669\u06F0-\u06F9]+(?:[.,\u066B\u066C][0-9\u0660-\u0669\u06F0-\u06F9]+)*"  # numbers
)
# Sentence end: . ! ? ؟ … ؛ or newline. Keeps closing quotes/brackets with the sentence.
_SENT = re.compile(r"[^.!?\u061F\u061B\u2026\n]+(?:[.!?\u061F\u061B\u2026]+[\"'»)\]]*|\n|$)")


def tokenize(text: str, *, keep_numbers: bool = True, keep_latin: bool = True) -> list[str]:
    """Split into word tokens; punctuation is dropped."""
    toks = _TOKEN.findall(text)
    out = []
    for t in toks:
        first = t[0]
        if first.isdigit() and not keep_numbers:
            continue
        if first.isascii() and first.isalpha() and not keep_latin:
            continue
        out.append(t)
    return out


def split_sentences(text: str) -> list[str]:
    """Rule-based splitter on . ! ? ؟ … ؛ and newlines. Does not know abbreviations."""
    sents = []
    for m in _SENT.finditer(text):
        s = m.group(0).strip()
        if s and re.search(r"\w", s):
            sents.append(s)
    return sents


_AL = re.compile(r"^(?:وال|فال|بال|كال|لل|ال)(?=[\u0621-\u064A]{2,})")


def strip_definite_article(token: str) -> str:
    """Remove a leading ال, or و/ف/ب/ك + ال (keeping the prefix letter).
    Not a stemmer. Needs two or more letters left, so 'الا' stays as is."""
    if token.startswith("لل"):
        rest = token[2:]
        return "ل" + rest if len(rest) >= 2 else token
    m = _AL.match(token)
    if not m:
        return token
    pre = m.group(0)
    rest = token[len(pre):]
    if pre in ("وال", "فال", "بال", "كال"):
        return pre[0] + rest
    return rest
