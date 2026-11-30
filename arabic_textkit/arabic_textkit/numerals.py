_ARABIC_INDIC = "٠١٢٣٤٥٦٧٨٩"
_EASTERN = "۰۱۲۳۴۵۶۷۸۹"  # Persian/Urdu digits
_TO_ASCII = {ord(c): str(i) for i, c in enumerate(_ARABIC_INDIC)}
_TO_ASCII.update({ord(c): str(i) for i, c in enumerate(_EASTERN)})
_TO_ARABIC = {ord(str(i)): c for i, c in enumerate(_ARABIC_INDIC)}
_TO_EASTERN = {ord(str(i)): c for i, c in enumerate(_EASTERN)}


def to_ascii_digits(text: str) -> str:
    """Arabic-Indic and Persian digits -> 0-9. Also maps ٫ (decimal) to '.' and ٬ to ','."""
    return text.translate(_TO_ASCII).replace("٫", ".").replace("٬", ",")


def to_arabic_indic(text: str) -> str:
    """0-9 -> ٠-٩ (the digits used in most of the Arab world's print)."""
    return text.translate(_TO_ARABIC)


def to_eastern_arabic_indic(text: str) -> str:
    """0-9 -> ۰-۹ (Persian/Urdu forms)."""
    return text.translate(_TO_EASTERN)
