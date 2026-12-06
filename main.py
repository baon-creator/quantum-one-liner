#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry.

Writes exactly one funny line, spoken by a quantum computer, to
/output/entry.txt. Standard library only.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

LINE = (
    "The second someone watches me work I have to commit to a single "
    "answer, which is why I do my best thinking when nobody's looking."
)

# Gate: /output/entry.txt must be UTF-8, 1-280 chars, not only whitespace.
assert 1 <= len(LINE) <= 280 and LINE.strip(), "entry out of gate range"


def write_line(path: str, line: str) -> None:
    """Write one line to path, readable by the grader (mode 0644)."""
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    os.chmod(path, 0o644)


def main() -> int:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    write_line(OUTPUT_PATH, LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
