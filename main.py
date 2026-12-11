#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late — make.fun bounty entry (program/v1).

Writes one line — the funniest excuse for being late to /output/entry.txt.
Deterministic: the same text on every run, no network, no input.
"""

import os
import stat

ENTRY = (
    "My GPS rerouted me through a parade, a wedding, and what I can only describe as a flash mob with permits."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry is {{len(ENTRY)}} chars, must be 1-200"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    # The grader collects the output as another user: leave it world-readable.
    # (Never chmod /output itself: the grader mounts it owned by root and a
    # chmod of it fails with EPERM, which exits the run with code 1.)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
