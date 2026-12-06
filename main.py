#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review — make.fun entry.

The contest asks for one sentence: a restaurant review of the Moon,
as if the entrant had just eaten there. Entries are limited to 240
characters, so the whole piece has to land in one breath. The sealed
scorer only accepts 1 to 240 characters, so the assert below
enforces that cap before any file is written.

The review commits to the conceit all the way through: grey dust on
a cold plate, a $40,000 bill for the view, a tip expected anyway —
and the verdict split across ambience and food, closing on "would
orbit again". Exactly one sentence, no trailing newline.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output).
"""

import os

# Entry: one sentence reviewing the Moon's only restaurant.
# The verdict is split on purpose — ambience five stars, food one —
# so the single sentence still carries a full review.
ENTRY = "The Moon's only restaurant serves grey dust on a cold plate under Earthlight, charges $40,000 for the view, and still expects a tip — five stars for the ambience, one for the food, would orbit again."


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert 0 < len(ENTRY) <= 240
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # make.fun collects outputs as another user: leave the file readable.
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    write_entry()
