#!/usr/bin/env python3
"""A desk mug sends one increasingly pointed afternoon text."""

import os
from pathlib import Path


# The coaster has witnessed three empty hours and said nothing. Coward.
MUG_TEXT = (
    "3pm. Your mug, empty since noon, a ring stain and abandonment issues. "
    "Even my coaster is judging you. Refill me before I text the kettle."
)


def deliver_the_plea() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # No trailing newline: a mug in distress does not add decoration.
    (output_dir / "entry.txt").write_text(MUG_TEXT, encoding="utf-8")


if __name__ == "__main__":
    deliver_the_plea()
