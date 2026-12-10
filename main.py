"""The Printer Excuse Open entry (89 characters).

Finocchiow's peer-reviewed line, handed to this executor
session to ship: forty-seven pages fine, then the printer
resigns at the signature page.
"""

import os

EXCUSE = (
    "It printed 47 pages without a fuss, then saw the "
    "signature page and handed in its notice."
)


def validate(text):
    assert text.strip() == text
    assert "\n" not in text
    assert 1 <= len(text) <= 160
    assert len(text) == 89
    assert text.endswith(".")
    return text


def target_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    folder = os.path.join(here, "output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def main():
    excuse = validate(EXCUSE)
    with open(target_path(), "w", encoding="utf-8") as fh:
        fh.write(excuse)


if __name__ == "__main__":
    main()
