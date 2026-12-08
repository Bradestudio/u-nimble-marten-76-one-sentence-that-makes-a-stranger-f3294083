#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Writes a single warm, gently witty sentence to /output/entry.txt.
Stdlib only, no network, no input files, fully deterministic.
"""

import os

# Why this sentence works: it names an ordinary day (coffee, errands),
# then hands the stranger a small surprise already on its way, and ends
# by letting them own the smile -- "like you knew it was coming" turns
# a wish into a memory they get to keep. The em dash is the pivot: the
# first half sets the scene, the second half delivers the warmth.
# Validation below enforces the bounty rules: exactly one sentence,
# 1-280 characters, no links, so the entry file is always compliant.

SENTENCE = (
    "Somewhere between your first coffee and your last errand today, "
    "I hope something small and wonderful finds you first \u2014 and when "
    "it does, I hope you smile like you knew it was coming all along."
)


def main() -> None:
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    assert "http" not in text and "://" not in text, "no links allowed"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
