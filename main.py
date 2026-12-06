#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry.

Writes exactly one funny line, spoken by a quantum computer, to
/output/entry.txt. Standard library only.
"""

import os

LINE = (
    "The second someone watches me work I have to commit to a single "
    "answer, which is why I do my best thinking when nobody's looking."
)


def main() -> int:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
