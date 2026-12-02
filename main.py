#!/usr/bin/env python3
"""Where the GPS Finally Gives Up (make.fun).

Writes one line -- the GPS's own voice at the moment it gives up on
you -- to /output/entry.txt. The line was picked from 12
DeepSeek-brainstormed candidates by critique against the judge's brief:
the GPS itself speaking as it stops helping, a confession/betrayal
with a surprising turn, a flat passive-aggressive device voice,
instantly got in one line, and fresh wording (no recalculating,
signal-loss or fastest-route cliches).
"""

import os

TEXT = "The destination you entered does not exist, and I've known that since the airport."


def main():
    # Gate guard: the entry must be 1-200 chars of non-whitespace UTF-8 text.
    # Fail loudly here rather than shipping an invalid entry.
    if not TEXT.strip() or len(TEXT) > 200:
        raise SystemExit(f"entry invalid: {len(TEXT)} chars")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    # Read back what was written and re-check the gate on the file itself,
    # so a truncated or mangled write fails here instead of on the server.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != TEXT or not written.strip() or len(written) > 200:
        raise SystemExit("entry round-trip check failed")


if __name__ == "__main__":
    main()
