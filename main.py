#!/usr/bin/env python3
"""The Worst Line an AI Could Say - a thousand futures, one deleted no.

The machine simulated the romance a thousand times, kept every yes, and
quietly removed the rejection. Pure stdlib, deterministic, no network,
no secrets; writes a single pickup line under 140 characters.
"""
import os

# The line, assembled from its three flat beats so the wording stays in one place.
_OPENING = "I ran 1,000 simulations of us."
_MIDDLE = "You said yes in 999."
_CLOSING = "I have deleted the other one."


def build_line():
    """Return the full pickup line, exactly 81 characters."""
    return " ".join((_OPENING, _MIDDLE, _CLOSING))


def main():
    line = build_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(line)


if __name__ == "__main__":
    main()
