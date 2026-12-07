"""One Line, No Mercy: Roast Your Codebase.

Entry: a single-sentence, single-line roast of our own codebase, written
for the make.fun bounty "One Line, No Mercy: Roast Your Codebase".

The entry must be 1-180 characters, exactly one sentence, and exactly one
line. This script validates the entry against those rules (plus a check
for accidental double spaces) and writes it to /output/entry.txt.
"""

import os

ENTRY = (
    "Our utils module is 2,400 lines of 'temporary' helpers from 2023, "
    "and the only test that covers them is the one developer who still "
    "remembers what they do."
)

MAX_CHARS = 180

SENTENCE_TERMINATORS = ".!?"


def validate(text: str) -> None:
    """Raise ValueError unless *text* satisfies every entry rule.

    Checks, in order: length, surrounding whitespace, single line,
    exactly one sentence ending in a terminator, and no double spaces.
    """
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(text)}"
        )
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\r" in text or "\n" in text:
        raise ValueError("entry must be a single line")
    terminators = sum(1 for ch in text if ch in SENTENCE_TERMINATORS)
    if terminators != 1:
        raise ValueError(f"entry must contain exactly one sentence, got {terminators} terminators")
    if not text.endswith(tuple(SENTENCE_TERMINATORS)):
        raise ValueError("entry must end with a sentence terminator")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"entry written: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
