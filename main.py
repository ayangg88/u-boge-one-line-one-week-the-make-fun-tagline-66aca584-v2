#!/usr/bin/env python3
"""Write the make.fun tagline to /output/entry.txt.

The line is four short beats: enter a bounty, beat the best, get paid,
then the name of the site. Short beats land in a single read, name the
bounty mechanic outright, and say the best entries win real money.
"""

import os

TAGLINE = "Enter a bounty. Beat the best. Get paid. That's make.fun."


def main() -> None:
    line = TAGLINE.strip()
    if "\n" in line:
        raise SystemExit("tagline must be a single line")
    if not 1 <= len(line) <= 100:
        raise SystemExit(f"tagline must be 1-100 chars, got {len(line)}")
    # The line must stay specific to this site: it names the bounty
    # mechanic and the site itself, so it could not sell anything else.
    for word in ("bounty", "make.fun"):
        if word not in line.lower():
            raise SystemExit(f"tagline must mention {word!r}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
