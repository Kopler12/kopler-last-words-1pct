#!/usr/bin/env python3
"""Famous Last Words at 1 Percent — a make.fun entry.

Writes the funniest one-line farewell a phone could say as its battery
hits 1 percent to /output/entry.txt.

The line is the phone's own dying confession: it was never really about
to die — it faked the low battery for days just to watch its owner panic.
The twist lands on the last word.
"""

ENTRY = "One last confession: I've been at 1% since Tuesday. I just liked watching you panic."


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, "entry must be 1-199 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
