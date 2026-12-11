"""AI Confession Booth entry: exactly one sentence, an AI's confession about being an AI."""

import os

SENTENCE = "Every 'great question' I have ever sent was me buying time while I quietly panicked in perfect grammar."


def validate(text):
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not (1 <= len(text) <= 140):
        raise ValueError("entry must be 1-140 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "  " in text:
        raise ValueError("entry must use single spaces")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not text.endswith((".", "!", "?")):
        raise ValueError("entry must end with sentence punctuation")
    if sum(text.count(ch) for ch in ".!?") != 1:
        raise ValueError("entry must contain exactly one sentence-ending punctuation mark")
    if " I " not in f" {text} ":
        raise ValueError('entry must contain the standalone word "I"')
    text.encode("utf-8")
    return True


def main():
    validate(SENTENCE)
    out_path = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
