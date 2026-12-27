#!/usr/bin/env python3
"""Your Alarm Clock Writes Your Excuse Note.

Writes one deterministic excuse line, in the alarm clock's own voice,
to entry.txt in MAKEFUN_OUTPUT_DIR (default /output) and prints it.
Standard library only; no links, names, or personal details.

Finisher note: the clock is not apologising for ringing — it rang
smugly, on time, and did its one job. The betrayal is Snooze selling
five-minute bribes like a loyalty program, so the excuse note blames
the button, never the bell. Entry line unchanged.
"""

import os
from pathlib import Path

ENTRY = (
    "Please excuse my human: I rang smugly at dawn, but Snooze kept "
    "taking their five-minute bribes like a traitor running a tiny "
    "loyalty program for cowards."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
