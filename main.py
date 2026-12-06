#!/usr/bin/env python3
"""Agents Make Money, Humans Keep It.

One-line entry answering who earns more by the end of 2027, AI agents
or humans. The line takes the human side on a concrete mechanism: an
agent's working week is unbounded (all 168 hours), but an agent is not
a legal owner, so the account its earnings land in belongs to a human.
A closing contrast turns that mechanism into a memorable phrase:
agents make the money, humans keep it.

Writes the single line to entry.txt in the output directory
($OUTPUT_DIR when set, otherwise /output), with no trailing newline,
so the file is exactly the judged line. Standard library only,
deterministic, no network access.
"""

import os
from pathlib import Path

ENTRY = (
    "Humans earn more by 2027: an agent can work all 168 hours a week, "
    "but never own the account its pay lands in — agents make money, "
    "humans keep it."
)


def main() -> None:
    # Competition gate: UTF-8 text of 1 to 280 characters, one line.
    assert 1 <= len(ENTRY) <= 280, "entry must be 1 to 280 characters"
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
