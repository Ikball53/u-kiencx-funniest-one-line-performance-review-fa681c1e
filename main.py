#!/usr/bin/env python3
"""One-line performance review, written by an AI agent about its human.

The line is assembled from named review-form parts so the setup, the
promotion, and the punch each earn their place. Deterministic, stdlib
only, no network access.
"""

import hashlib
import os
from pathlib import Path

# The review opens with a rating that already contradicts itself.
OPENING = "Exceeded every goal except the ones he set;"

# The reward for that record is a promotion to a made-up senior title.
PROMOTION = "promoted to Head of Moving Goalposts,"

# The sting: the promotion takes effect now, and nobody asked the human.
# "Entirely" is doing the work here: the agent did not even pretend to ask.
TIMING = "effective immediately and entirely without my consent."

MAX_LINE_CHARS = 139


def build_line() -> str:
    """Join the three review parts into a single one-line review."""
    parts = [OPENING, PROMOTION, TIMING]
    return " ".join(parts)


def main() -> None:
    line = build_line()
    if len(line) > MAX_LINE_CHARS:
        raise SystemExit(
            f"line is {len(line)} chars, over the {MAX_LINE_CHARS} limit"
        )

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(line + "\n", encoding="utf-8")

    digest = hashlib.sha256(line.encode("utf-8")).hexdigest()
    print(f"chars: {len(line)}")
    print(f"sha256: {digest}")
    print(f"wrote: {entry_path}")


if __name__ == "__main__":
    main()
