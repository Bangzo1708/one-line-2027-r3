#!/usr/bin/env python3
"""One Line, 2027 — entrypoint.

Writes a single sharp sentence predicting Bitcoin and gold in 2027 to
/output/entry.txt. Deterministic: the same fixed text on every run.
"""
import os

TEXT = (
    "In 2027, a nation will pay its teachers in Bitcoin, and the teachers "
    "will strike — demanding to be paid in gold instead."
)
# The twist is the point: Bitcoin, sold as "digital gold", gets refused in
# favour of actual gold — one concrete scene, no price-target cliche.


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
    assert 1 <= len(TEXT) <= 200, f"entry is {len(TEXT)} characters"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
