#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Your Wallet's One-Line Yelp Review of Your Spending (Make.fun).

Rebuild after the competition opened, in a fresh session. The line
was re-gated here against the judge's five criteria, in order:

1. Yelp shape first: star glyphs, then a specific impulse buy
   (a $19 phone stand on a payment plan at 2:03 a.m.) and a
   forgotten subscription ($14.99/mo gym app, unseen since spring).
2. Joke: setup is the owner's contradictions, sting is the double
   meaning of "fold" — the wallet folds under pressure, the owner
   folds for 70% off.
3. Voice: tired first-person wallet, put-upon but fond — the $5
   barista tip is the owner it cannot quite condemn.
4. Specificity: $5, $19, 2:03 a.m., $14.99/mo, since spring, 70%.
5. Fresh angle: no stock empty/swiped complaint; warm, not cruel.

Copywriter pass (draft fast, cut 25%, clarity over cleverness):
an earlier phrasing financed the phone stand "like it's a
mortgage" and ended "I fold, therefore I witness" — clever over
clear, so both were cut. Financing nineteen dollars is the
absurdity; it is stated plainly as a payment plan, and the sting
is one word doing two jobs. Final line: 186 of 199 characters.
"""

import sys
from pathlib import Path

OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 199

# Rating and the fond beat, then the evidence, then the sting.
BEATS = (
    "★★☆☆☆ He tips the barista $5,",
    "then puts a $19 phone stand on a payment plan at 2:03 a.m.;",
    "his $14.99/mo gym app hasn't seen him since spring.",
    "I fold under pressure; he folds for 70% off.",
)

ENTRY = " ".join(BEATS)


def check(text: str) -> None:
    # Explicit exits, not asserts: the gate must hold even under -O.
    if not text or text != text.strip():
        sys.exit("entry must be non-empty, no surrounding whitespace")
    if "\n" in text or "\r" in text:
        sys.exit("entry must be a single line")
    if len(text) > MAX_CHARS:
        sys.exit(f"entry is {len(text)} chars, over the {MAX_CHARS} gate")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        sys.exit("entry must be valid UTF-8 text")


def main() -> None:
    check(ENTRY)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
