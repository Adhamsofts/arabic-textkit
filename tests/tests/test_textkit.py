from arabic_textkit import *
from arabic_textkit.__main__ import main


def test_diacritics_and_tatweel():
    assert strip_diacritics("مُحَمَّدٌ") == "محمد"
    assert strip_tatweel("الســـلام") == "السلام"
    assert normalize("اللَّـغَـةُ العَرَبِيَّةُ") == "اللغة العربية"


def test_letter_normalization():
    assert normalize("أحمد إبراهيم آمن") == "احمد ابراهيم امن"
    assert normalize("مصطفى") == "مصطفي"
    assert normalize("مدرسة") == "مدرسة"  # teh marbuta kept by default
    assert normalize("مدرسة", teh_marbuta=True) == "مدرسه"
    assert normalize("مؤمن سائل", hamza_carriers=True) == "مومن سايل"
    assert normalize("کتاب") == "كتاب"  # Persian kaf


def test_repeats_and_whitespace():
    assert collapse_repeats("مشششششش") == "مشش"
    assert collapse_repeats("هههههه", 1) == "ه"
    assert normalize("  كلمة   كلمة \n ") == "كلمة كلمة"
    assert normalize("رائع!!!!", repeats=2) == "رائع!!"


def test_presentation_forms_folded():
    assert normalize("\ufefb") == "لا"


def test_numerals():
    assert to_ascii_digits("٢٠٢٦ و ۱۲۳") == "2026 و 123"
    assert to_ascii_digits("٣٫١٤") == "3.14"
    assert to_arabic_indic("سنة 2026") == "سنة ٢٠٢٦"
    assert to_eastern_arabic_indic("45") == "۴۵"


def test_tokenize():
    assert tokenize("ذهب أحمد إلى المدرسة، في 2026!") == ["ذهب", "أحمد", "إلى", "المدرسة", "في", "2026"]
    assert tokenize("AI و NLP") == ["AI", "و", "NLP"]
    assert tokenize("AI و NLP 5", keep_latin=False, keep_numbers=False) == ["و"]
    assert tokenize("السعر ٣٫٥ جنيه") == ["السعر", "٣٫٥", "جنيه"]


def test_sentences():
    t = "كيف حالك؟ أنا بخير. شكرا!\nإلى اللقاء"
    assert split_sentences(t) == ["كيف حالك؟", "أنا بخير.", "شكرا!", "إلى اللقاء"]
    assert split_sentences("") == []
    assert split_sentences("قال: «تعال!» ثم ذهب.") == ["قال: «تعال!»", "ثم ذهب."]


def test_definite_article():
    assert strip_definite_article("الكتاب") == "كتاب"
    assert strip_definite_article("والكتاب") == "وكتاب"
    assert strip_definite_article("للمدرسة") == "لمدرسة"
    assert strip_definite_article("الا") == "الا"
    assert strip_definite_article("كتاب") == "كتاب"


def test_stopwords():
    toks = tokenize("ذهب أحمد إلى المدرسة في الصباح")
    assert remove_stopwords(toks) == ["ذهب", "أحمد", "المدرسة", "الصباح"]
    assert "الي" in STOPWORDS and "في" in STOPWORDS


def test_pipeline():
    assert clean("الســـلام عليكم ٢٠٢٦!!!") == ["السلام", "عليكم", "2026"]
    assert clean("ذهبَ أحمدُ إلى المدرسة", stopwords=True) == ["ذهب", "احمد", "المدرسة"]


def test_arabizi_lexicon_and_rules():
    assert arabizi_to_arabic("7abibi") == "حبيبي"
    assert arabizi_to_arabic("Shokran ya 3arabi") == "شكرا يا عربي"
    assert arabizi_to_arabic("mesh 3aref") == "مش عرف"
    assert arabizi_to_arabic("kheir") == "خير"
    assert arabizi_to_arabic("ana fe 2024") == "أنا في 2024"


def test_arabizi_digits_and_digraphs():
    assert arabizi_to_arabic("sha3b") == "شعب"
    assert arabizi_to_arabic("baab") == "باب"
    assert arabizi_to_arabic("3'ayr") == "غير"
    assert arabizi_to_arabic("7aga") == "حجا"  # g=ج (Egyptian), final a=ا
    assert arabizi_to_arabic("") == ""


def test_cli(capsys):
    main(["normalize", "الســـلام"])
    assert capsys.readouterr().out.strip() == "السلام"
    main(["arabizi", "7abibi"])
    assert capsys.readouterr().out.strip() == "حبيبي"
