import argparse
import sys

from . import (arabizi_to_arabic, clean, normalize, split_sentences, to_ascii_digits)


def main(argv=None):
    ap = argparse.ArgumentParser(prog="arabic-textkit", description="Arabic text preprocessing")
    ap.add_argument("command", choices=["normalize", "tokens", "sentences", "digits", "arabizi"])
    ap.add_argument("text", nargs="?", help="text (reads stdin if omitted)")
    a = ap.parse_args(argv)
    text = a.text if a.text is not None else sys.stdin.read()
    if a.command == "normalize":
        print(normalize(text, repeats=2))
    elif a.command == "tokens":
        print("\n".join(clean(text)))
    elif a.command == "sentences":
        print("\n".join(split_sentences(text)))
    elif a.command == "digits":
        print(to_ascii_digits(text))
    else:
        print(arabizi_to_arabic(text))


if __name__ == "__main__":
    main()
