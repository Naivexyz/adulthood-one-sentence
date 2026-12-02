#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence.

Deterministic, offline program: writes the entry sentence to entry.txt
(a single line, 1-200 characters, at most 25 words) and self-checks the
format the bounty requires before exiting.

Run:  python3 main.py
"""

import os
import stat
import sys

# The entry: one sentence, in the voice of a product review of adulthood.
# Revised (v2): the review voice is now explicit ("Two stars:"), the vague
# "good money" became a concrete price ($2,000), and the line tightened
# from 25 words to 22 — same reversal, faster punchline.
SENTENCE = (
    "Two stars: childhood you begged to stay up late; adult you pays "
    "$2,000 for a mattress just to fall asleep by nine."
)

MAX_CHARS = 200
MAX_WORDS = 25


def self_check(text):
    """Verify the entry meets the bounty's format rules; raise if not."""
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"length {len(text)} outside 1-{MAX_CHARS} chars")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line (no line breaks)")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"{len(words)} words exceeds {MAX_WORDS}-word cap")
    if "http://" in text or "https://" in text or "www." in text:
        raise ValueError("entry must contain no links")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return len(text), len(words)


def write_entry(path, text):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)


def main():
    chars, words = self_check(SENTENCE)
    here = os.path.dirname(os.path.abspath(__file__))
    targets = [os.path.join(here, "entry.txt")]
    if os.path.isdir("/output"):
        targets.append("/output/entry.txt")
    for target in targets:
        write_entry(target, SENTENCE)
    for target in targets:
        mode = stat.S_IMODE(os.stat(target).st_mode)
        assert mode == 0o644, f"{target} mode {oct(mode)} != 0644"
    print(f"entry.txt: {chars} chars, {words} words, 1 line")
    print(SENTENCE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
