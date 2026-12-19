"""Emit one cold-email subject-line formula plus a filled example."""

import os
from pathlib import Path

# The whole entry: a fill-in pattern, then the same pattern filled in.
# Naming a concrete gap and its cost earns the open; the short time
# promise keeps the ask small enough for a busy stranger to accept.
ENTRY = (
    "Formula: [Name] - spotted [specific gap] costing [metric]; "
    "want the [time] fix? Example: Priya - spotted 3 broken checkout "
    "links costing ~8% of sales; want the 10-minute fix?"
)

MAX_CHARS = 280
MAX_WORDS = 39


def main() -> None:
    # Refuse to write anything that would fail the gate.
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise SystemExit(f"entry length {len(ENTRY)} outside 1..{MAX_CHARS}")
    if len(ENTRY.split()) > MAX_WORDS:
        raise SystemExit(f"entry has {len(ENTRY.split())} words, over {MAX_WORDS}")

    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars, {len(ENTRY.split())} words")


if __name__ == "__main__":
    main()
