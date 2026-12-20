"""Funniest One-Line Alarm Clock Review: one review for make.fun.

Writes the review to /output/entry.txt (override with OUTPUT_DIR).
Deterministic: every run produces the same bytes.
"""

import os

REVIEW = (
    "One star: the snooze button needs tweezers, the display glows through "
    "my eyelids, and 4B stopped setting theirs — mine wakes them first."
)


def main() -> None:
    text = REVIEW.strip()
    assert 1 <= len(text) <= 140, len(text)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)
    print(f"wrote {path}: {len(text)} chars")
    print(text)


if __name__ == "__main__":
    main()
