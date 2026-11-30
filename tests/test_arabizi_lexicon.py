import re

import pytest

from arabic_textkit.arabizi import LEXICON, arabizi_to_arabic

# Everyday Egyptian words whose spelling the letter rules cannot recover,
# because Latin chat spelling drops the short vowels (and the final teh marbuta).
EVERYDAY_WORDS = {
    "7aga": "حاجة", "haga": "حاجة", "lesa": "لسه", "bardo": "برضو", "awy": "أوي",
    "kteer": "كتير", "tab3an": "طبعا", "ma3lesh": "معلش", "la2": "لأ",
}


@pytest.mark.parametrize("latin,arabic", sorted(EVERYDAY_WORDS.items()))
def test_everyday_words_come_from_the_lexicon(latin, arabic):
    assert arabizi_to_arabic(latin) == arabic


def test_lexicon_lookup_ignores_case_and_works_inside_a_sentence():
    assert arabizi_to_arabic("Ma3lesh ya 7AGA") == "معلش يا حاجة"


@pytest.mark.parametrize("latin,arabic", sorted(LEXICON.items()))
def test_every_lexicon_entry_is_well_formed_and_round_trips(latin, arabic):
    assert latin == latin.lower() and re.fullmatch(r"[a-z0-9']+", latin)
    assert re.fullmatch(r"[\u0621-\u064A ]+", arabic), arabic
    assert arabizi_to_arabic(latin) == arabic
