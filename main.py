#!/usr/bin/env python3
"""make.fun entry: Bitcoin Next Friday: One Number, One Reason.

Writes one line (<=160 chars) to /output/entry.txt: a single exact
Bitcoin USD call for next Friday with one concrete reason.
Context checked 2026-12-16: BTC ~$45k after failing to hold that
level, roughly $646m in liquidations, dollar index near 106, and
the $43,600 area as the next level dip-buyers watch. The call prices
a continuation leg rather than a relief bounce into resistance.
"""

import os

ENTRY_TEXT = (
    "$42,750 next Friday: $45k failed twice and $646m in liquidations "
    "cleared longs; with the dollar index at 106, dip-buyers wait for $43,600."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_ENTRY_CHARS = 160


def render_entry() -> str:
    text = ENTRY_TEXT + "\n"
    assert "\n" not in ENTRY_TEXT, "entry must be a single line"
    assert 1 <= len(ENTRY_TEXT) <= MAX_ENTRY_CHARS, "entry out of range"
    return text


def main() -> None:
    os.umask(0o022)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(render_entry())
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
