"""arabic-textkit: dependency-free Arabic text preprocessing."""
from .normalize import (
    strip_diacritics, strip_tatweel, normalize_letters, collapse_repeats,
    strip_punctuation, normalize,
)
from .numerals import to_ascii_digits, to_arabic_indic, to_eastern_arabic_indic
from .tokenize import tokenize, split_sentences, strip_definite_article
from .stopwords import STOPWORDS, remove_stopwords
from .arabizi import arabizi_to_arabic
from .pipeline import clean

__version__ = "0.1.0"
__all__ = [
    "strip_diacritics", "strip_tatweel", "normalize_letters", "collapse_repeats",
    "strip_punctuation", "normalize", "to_ascii_digits", "to_arabic_indic",
    "to_eastern_arabic_indic", "tokenize", "split_sentences",
    "strip_definite_article", "STOPWORDS", "remove_stopwords",
    "arabizi_to_arabic", "clean",
]
