#!/usr/bin/env python3
"""Sorry, I Heard That Wrong — make.fun entry.

Writes one single-line apology from a smart speaker that misheard its
owner, to /output/entry.txt. Python 3 standard library only, fully
deterministic, no network access.

The joke: the owner asked for a "timer for ten minutes" and the speaker
heard "ten mimes" — then the undercut lands twice, because mimes never
speak, and now they are silently occupying the kitchen.
"""

import os

ENTRY = (
    "Sorry, I heard 'timer for ten minutes' as 'ten mimes.' "
    "They're in the kitchen, and none of them will speak to me."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate guard: the sealed scorer requires /output/entry.txt to be
    # UTF-8 text of 1 to 140 characters, not only white space, on a
    # single line. Fail loudly here rather than shipping an invalid entry.
    assert isinstance(ENTRY, str), "entry must be a string"
    assert 1 <= len(ENTRY) <= 140, f"entry length {len(ENTRY)} outside 1..140"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only white space"
    ENTRY.encode("utf-8")  # raises if the text is not valid UTF-8
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
