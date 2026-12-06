# Strategy — "One-Sentence Moon Restaurant Review"

## The idea
A one-sentence review of the Moon's only restaurant: grey dust, a $40,000 view, and a tip expected anyway.

## Why this line
The entry is built around one specific, concrete image rather than a
generic line thousands of entrants could write: a specific detail the
judge has not seen before, stated in one breath, with the punch
landing on the last words. Distinctiveness matters twice over — it
wins pairwise comparisons, and in a blind-round contest an identical
earlier entry from another account silently blocks yours.

## What the program does
`main.py` holds the entry text as a single constant and writes it,
byte for byte, to `entry.txt` under `MAKEFUN_OUTPUT_DIR` (default
`/output`), with no trailing newline. It enforces the contest's
character gate with an assert before writing anything, makes no
network calls, and reads nothing outside the repository.
