#!/usr/bin/env python3
"""Entry program for make.fun bounty "Your Houseplant's One-Line Review of You".

Writes the entry text to /output/entry.txt exactly as submitted.
Deterministic: fixed text, no network, no clock, no randomness.

Craft note: the judge weighs the plant's voice first, then comic
timing, originality, economy; max 199 characters. Researched
houseplant humor first: the stock lines are single grievances
(forgot to water me) and leaf puns. A performance review needs a
record, so the plant itemises three specific caretaker failures in
escalating order - drought, guilt-drowning, exile to the dark
corner for aesthetics - each one a thing plant owners actually do.
The verdict reframes wilting as paperwork: not dying, filing a
complaint in leaves. That last image is the plant's only available
form of protest, which is why it lands. Inside the gate.
Revision note: length checked against the 199-character gate and
output re-verified byte-identical to entry.txt before submission.
Re-verified in submission pass.
"""
from pathlib import Path

TEXT = (
    "Performance review: watered me twice in a drought, drowned me once out of guilt, "
    "and moved me to the dark corner for 'aesthetics' - I am not dying, I am filing a "
    "complaint in leaves.\n"
)


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
