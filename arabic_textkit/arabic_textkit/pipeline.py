from .normalize import normalize
from .numerals import to_ascii_digits
from .stopwords import remove_stopwords
from .tokenize import tokenize


def clean(text: str, *, ascii_digits: bool = True, stopwords: bool = False,
          repeats: int | None = 2, **normalize_kwargs) -> list[str]:
    """normalize -> digits -> tokenize (-> drop stopwords). Returns tokens."""
    text = normalize(text, repeats=repeats, **normalize_kwargs)
    if ascii_digits:
        text = to_ascii_digits(text)
    toks = tokenize(text)
    return remove_stopwords(toks) if stopwords else toks
