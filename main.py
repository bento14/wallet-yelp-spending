#!/usr/bin/env python3
"""Make.fun entry v2: "Your Wallet's One-Line Yelp Review of Your Spending".

One wallet, one file: write a single line of plain text to
/output/entry.txt and nothing else. Before writing, the line is
checked against the competition gate (1-199 chars, one line, UTF-8).

Why a v2: v1 (tip / phone stand on a payment plan / ghosted gym
app / fold pun) dropped from 886/4450 in round 1 to 2542/5110 in
round 2. Its wallet was only implied by the closing pun, and its
three-beat list read like the rest of the field. This version names
the reviewer in the first word, opens with Yelp-regular framing,
and builds the joke on a contrast instead of a list.

First draft of the v2 line, in the wallet's own voice:

    Two stars. Management negotiated two dollars off spinach like
    a hostage exchange, then paid nine dollars to have soup
    carried across the street, and pays for a meditation app that
    has not been opened since March. I admire the drama; I fund it.

The draft's sting was right but the setup rambled, so it goes
through the copywriter 5-pass edit in the second pass below.

Second editing pass (genuine restructure, 5 passes): structure —
the reviewer now introduces itself first ("Wallet, regular
unfortunately"), because criterion 1 asks for a wallet's Yelp
review and v1 left that implied. Cuts — "negotiated ... like a
hostage exchange" and "to have soup carried" were throat-clearing;
the contrast only needs haggle-$2 against tip-$9. Clarity — the
subscription reads "for meditation unopened since March", not a
person meditating unopened. Voice — read aloud, haggle/tip/pays
gives the tired rhythm, and "regular unfortunately" carries the
put-upon fondness in two words. Power — "midnight" was bought
with the cut words so the soup tip gains a specific hour, and the
sting stays five words: admire the drama, fund it. Final line,
195 characters:

    ★★☆☆☆ Wallet, regular unfortunately: he haggles $2 off
    spinach, tips $9 for midnight soup across the street, and
    pays $11.99/mo for meditation unopened since March. I admire
    the drama; I fund it.

Why it beats v1, criterion by criterion: (1) the wallet and the
Yelp-regular framing are explicit in the first three words, with
star glyphs, a midnight impulse tip and a forgotten subscription;
(2) the joke is a contrast that resolves in the sting, not a
three-beat list ending in a pun; (3) "regular unfortunately" plus
"I admire the drama" is put-upon and fond at once; (4) spinach,
midnight soup across the street and meditation unopened since
March could only be this owner; (5) admire/fund is a fresh angle,
warm rather than cruel, with no empty-or-swiped stock line.
"""

import sys
from pathlib import Path

MAX_CHARS = 199
OUTPUT_PATH = Path("/output/entry.txt")

# The review in its three Yelp parts: rating + reviewer, the haggle
# against the midnight tip and the forgotten subscription, then the sting.
RATING_AND_REVIEWER = "★★☆☆☆ Wallet, regular unfortunately:"
CONTRAST_AND_SUBSCRIPTION = (
    "he haggles $2 off spinach, tips $9 for midnight soup across "
    "the street, and pays $11.99/mo for meditation unopened since March."
)
STING = "I admire the drama; I fund it."

ENTRY = f"{RATING_AND_REVIEWER} {CONTRAST_AND_SUBSCRIPTION} {STING}"


def validate_entry(text: str) -> None:
    if not text or text != text.strip():
        sys.exit("entry must be non-empty with no surrounding whitespace")
    if len(text) > MAX_CHARS:
        sys.exit(f"entry is {len(text)} chars, over the {MAX_CHARS}-char gate")
    if "\n" in text or "\r" in text:
        sys.exit("entry must be a single line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        sys.exit("entry must be valid UTF-8 text")


def main() -> None:
    validate_entry(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
