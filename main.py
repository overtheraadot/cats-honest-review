#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes a single honest cat review of its human to entry.txt.
The review is about the food service: late meals, the chef
sleeping on the job, and a menu that never changes.
Pure Python 3 standard library, no network, deterministic.
The output is exactly one line, 113 characters, no trailing newline.
"""

import os

REVIEW = (
    "One star: the chef sleeps through dinner, serves the same "
    "kibble every day, and still expects a tip in headbutts."
)


def main():
    text = REVIEW
    assert isinstance(text, str)
    assert 1 <= len(text) <= 120, f"review must be 1-120 chars, got {len(text)}"
    assert text.strip(), "review must not be only whitespace"
    assert "\n" not in text, "review must be a single line"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        if os.path.isdir("/output"):
            output_dir = "/output"
        else:
            output_dir = "./out"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
