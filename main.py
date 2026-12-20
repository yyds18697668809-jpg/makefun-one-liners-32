"""Toddler's One-Line Negotiation: one spoken line for make.fun.

Writes the line to /output/entry.txt (override with OUTPUT_DIR).
Deterministic: every run produces the same bytes.
"""

import os

LINE = (
    "Three peas, but only if the peas say sorry first — then you read "
    "the dinosaur book to them, not me."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 120, len(text)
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
