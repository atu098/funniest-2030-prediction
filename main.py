#!/usr/bin/env python3
"""Write one funny, realistic one-line prediction about 2030."""

# Draft notes (funniest-2030-prediction):
# - The brief wants a headline a reasonable person could imagine in 2030,
#   so I anchored the joke in an ordinary family errand, not sci-fi.
# - Drone delivery in nine minutes is the futuristic half: specific,
#   plausible, and easy to picture on a normal weeknight.
# - Dad driving across town anyway is the human half: technology gets
#   faster, but a thrifty parent's habits do not upgrade on schedule.
# - The 40 cents matters. A vague "save money" is flat; a tiny exact
#   amount makes the long drive funnier and more believable.
# - Store-brand ketchup adds a grocery-aisle detail everyone knows,
#   and it keeps the target on a situation, never on a real person.
# - I rejected robot-barista lines because the brief itself names
#   them, so half the field will probably arrive with one.
# - I also cut a fridge-judging-me draft: funny, but the dad version
#   is warmer, and warmth is scored in an entry's favour.
# - "Still" is the hinge word: it carries the whole prediction that
#   2030 changes the gadgets faster than it changes the family.
# - One sentence, no setup clause, reads aloud in one breath, and it
#   stays well inside the 160-character gate with room to spare.
# - Nothing here needs explaining to a grandparent or a kid, which
#   is my test for the wholesome, all-ages requirement.

import os
import sys

LINE = (
    "In 2030, drones will deliver dinner in nine minutes, and Dad "
    "will still drive across town to save 40 cents on store-brand ketchup."
)
MAX_CHARS = 160


def main() -> int:
    # Gate self-check: 1..160 characters, single line, not blank.
    if not 1 <= len(LINE) <= MAX_CHARS:
        print(f"gate: length {len(LINE)} outside 1..{MAX_CHARS}", file=sys.stderr)
        return 1
    if "\n" in LINE or not LINE.strip():
        print("gate: entry must be one non-blank line", file=sys.stderr)
        return 1
    if not LINE.endswith("."):
        print("gate: prediction should end as a complete sentence", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to {path}: {LINE}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
