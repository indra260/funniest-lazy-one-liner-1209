#!/usr/bin/env python3
"""Funniest lazy one-liner.

Writes one deterministic line to /output/entry.txt. The laziness is
shown through one specific witness -- a fitness tracker lowering its
standards to breathing -- and the twist lands on the final word.
Winner of the internal duel recorded in DUEL.md.
"""

import os

LINE = "My fitness tracker just offered to log breathing as today's workout."  # 68 chars


def main() -> None:
    # Gate: 1-200 characters; trailing newline is not part of the joke.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, gate is 1-200"
    assert LINE.strip() == LINE and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
