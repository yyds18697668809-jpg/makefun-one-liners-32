"""The Funniest Text Your Dog Would Send You: one text for make.fun.

Writes the text to /output/entry.txt (override with OUTPUT_DIR).
Deterministic: every run produces the same bytes.
"""

import os

TEXT = (
    "update: barked at the delivery van again. it left. that is 214 wins, "
    "zero losses, and still no chicken. explain."
)


def main() -> None:
    text = TEXT.strip()
    assert 1 <= len(text) <= 160, len(text)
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
