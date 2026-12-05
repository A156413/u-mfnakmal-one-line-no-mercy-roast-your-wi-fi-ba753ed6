#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes one brutal line roasting my own Wi-Fi network to /output/entry.txt.
The gate requires UTF-8 text of 1 to 180 characters, a single line, and
nothing but whitespace is not allowed, so the program validates the line
before writing it and leaves the file world-readable (mode 0644).
"""

import os

# The roast, built from its two beats: the lying signal, then the betrayal.
SETUP = "My Wi-Fi shows five bars and has the backbone of a jellyfish"
PUNCH = (
    "full signal, zero follow-through, and it always ghosts me "
    "the second a call actually matters."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 180


def build_roast() -> str:
    """Join the setup and the punch into one single-line roast."""
    line = SETUP + " \u2014 " + PUNCH
    return " ".join(line.split())


def main() -> None:
    roast = build_roast()
    if not roast.strip():
        raise SystemExit("roast must not be blank")
    if len(roast) > MAX_CHARS:
        raise SystemExit(f"roast is {len(roast)} chars, over {MAX_CHARS}")
    if "\n" in roast or "\r" in roast:
        raise SystemExit("roast must be exactly one line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as out:
        out.write(roast)
    os.chmod(OUTPUT_PATH, 0o644)
    print(f"wrote {len(roast)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
