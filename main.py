#!/usr/bin/env python3
"""A five-star review for an alarm clock with faith in me."""

import os

LINE = (
    "Five stars: screams like a fire alarm, forgives like a snooze button, "
    "and still believes tomorrow I'll be a morning person."
)
CHAR_LIMIT = 140


def validate_review(text):
    """A review worth five stars still has to fit on one line."""
    if not text.strip():
        raise SystemExit("review must not be blank")
    if "\n" in text or "\r" in text:
        raise SystemExit("review must be one line")
    if len(text) > CHAR_LIMIT:
        raise SystemExit(f"review is {len(text)} chars; limit {CHAR_LIMIT}")


def publish():
    validate_review(LINE)
    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    publish()
