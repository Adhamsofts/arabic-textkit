# arabic-textkit

Small, dependency-free Python toolkit for cleaning Arabic text before it goes into an NLP model, a search index or a database. It also turns Arabizi (Arabic chat written in Latin letters and digits, like `7abibi` or `3arabi`) back into Arabic script.

Pure standard library. Python 3.10+. About 300 lines you can read in one sitting.

![Terminal session: the normalize, digits, arabizi and tokens commands, then the test run](docs/demo.png)

The screenshot is a real run of the commands shown.

## Why

Arabic text is messy in ways English text is not. The same word shows up with and without diacritics, with stretched letters (`الســـلام`), with four spellings of alef, with Arabic-Indic or ASCII digits, or typed on a phone in Latin letters. If you do not unify these first, `أحمد` and `احمد` count as two different words, and your search, classifier or embedding sees noise. Most Arabic chat data from Egypt and the Levant also has a large share of Arabizi.

## Install

```bash
git clone https://github.com/Adhamsofts/arabic-textkit
cd arabic-textkit
pip install .
```

## Quick example

```python
from arabic_textkit import (normalize, clean, split_sentences,
                            to_ascii_digits, arabizi_to_arabic, strip_definite_article)

normalize("اللَّـغَـةُ العَرَبِيَّةُ")          # 'اللغة العربية'
normalize("أحمد إبراهيم", repeats=2)            # 'احمد ابراهيم'
normalize("مشششششش", repeats=2)                # 'مشش'
to_ascii_digits("سنة ٢٠٢٦")                     # 'سنة 2026'

clean("الســـلام عليكم ٢٠٢٦!!!")                # ['السلام', 'عليكم', '2026']
clean("ذهبَ أحمدُ إلى المدرسة", stopwords=True) # ['ذهب', 'احمد', 'المدرسة']

split_sentences("كيف حالك؟ أنا بخير. شكرا!")    # ['كيف حالك؟', 'أنا بخير.', 'شكرا!']
strip_definite_article("والكتاب")               # 'وكتاب'

arabizi_to_arabic("Shokran ya 3arabi")          # 'شكرا يا عربي'
arabizi_to_arabic("sha3b")                      # 'شعب'
```

Command line:

```bash
python -m arabic_textkit normalize "الســـلام"
python -m arabic_textkit arabizi "7abibi"
```

## What is in it

| Function | What it does |
|---|---|
| `strip_diacritics`, `strip_tatweel` | Remove harakat, tanween, shadda, sukun, dagger alef, Quranic marks, and the kashida `ـ` |
| `normalize_letters` | Unify أ إ آ ٱ to ا, ى to ي, Persian ک/ی to ك/ي. Optional: ة to ه, ؤ/ئ to و/ي |
| `collapse_repeats` | Shorten stretched letters (`هههههه` to `هه`) |
| `normalize` | All of the above in one call, plus NFKC (folds presentation forms like ﻻ) and whitespace cleanup |
| `to_ascii_digits`, `to_arabic_indic` | Convert between ٠١٢٣ / ۰۱۲۳ and 0123, including the Arabic decimal separator |
| `tokenize` | Words, numbers and Latin words; drops punctuation |
| `split_sentences` | Splits on `. ! ? ؟ … ؛` and newlines, keeps closing quotes with the sentence |
| `strip_definite_article` | Removes ال, وال, فال, بال, كال, لل |
| `remove_stopwords`, `STOPWORDS` | About 85 frequent MSA function words and a few Egyptian ones |
| `arabizi_to_arabic` | Rule-based Latin-letters-to-Arabic with a lexicon of common chat words |
| `clean` | normalize, digits, tokenize, optional stopwords |

Defaults are conservative: `ة` and hamza carriers are left alone unless you ask, because merging them hurts some tasks.

## Honest scope

- This is preprocessing, not morphology. There is no stemmer or lemmatizer. For that, use [CAMeL Tools](https://github.com/CAMeL-Lab/camel_tools) or Farasa.
- `strip_definite_article` only removes the article. It does not handle other prefixes or suffixes.
- The stopword list is short and hand-picked, not a corpus-derived list. Pass your own with `remove_stopwords(tokens, stopwords=...)`.
- Sentence splitting is rule-based and does not know abbreviations or decimal points in odd places.
- Arabizi conversion is lossy by nature, because Latin spelling drops short vowels. It uses Egyptian-leaning choices (`g` is ج, `9` is ق, `2` is ء) and a lexicon for common words. Expect good results on short chat words and guesses on the rest. It does not do dialect identification or spelling correction.
- Normalization is lossy on purpose. Keep the original text if you need it back.

## Tests

```bash
pip install pytest
python -m pytest -q
```

## License

MIT
